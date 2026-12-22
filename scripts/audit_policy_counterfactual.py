"""Opt-in counterfactual probes against a real native PPO checkpoint.

Feature edits are controlled interventions on cloned semantic inputs derived from
real native snapshots; they are not claimed to be observed game states.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import torch

from action_contract import ACTION_DIMS
from cpp_lobby_env import CppTFTLobbyWrapper
from policy import TFTPolicy
from scripts.evaluate_checkpoints import action_dict, as_mask_batch, native_semantic_state_for_players
from semantic_observation import (
    SEMANTIC_ENTITY_FEATURES, SEMANTIC_ENTITY_OFFSET,
    build_semantic_state_checkpoint_contract, catalog_identity,
    semantic_item_state_tensors,
)
from viewer.session import _validate_checkpoint_observation_dimensions, _validate_viewer_checkpoint_payload

ACTION_NAMES = {
    0: "buy", 1: "buy_xp", 2: "reroll", 3: "move_bench", 4: "move_board",
    5: "sell", 6: "pass", 7: "equip_item", 8: "craft_and_equip",
}


def _contrast(value):
    return 0.8 if float(value) < 0.5 else 0.2


def _intervene(state, group, global_names):
    numeric = state["numeric"].clone()
    names = {name: index for index, name in enumerate(global_names)}
    changes = []

    def change(row, index, name):
        before = float(numeric[row, index].item())
        after = _contrast(before)
        numeric[row, index] = after
        changes.append({"row": row, "feature": name, "index": index,
                        "before": before, "after": after})

    if group == "economy_and_interest":
        selected = ("gold/200", "gold_before_interest/200", "interest_if_resolved_now/5")
        for name in selected:
            for row in range(numeric.shape[0]):
                change(row, names[name], name)
    elif group == "actions_taken_this_round":
        name = "actions_taken_this_round/10"
        for row in range(numeric.shape[0]):
            change(row, names[name], name)
    elif group == "shop_unit_cost":
        start = SEMANTIC_ENTITY_OFFSET + 37 * SEMANTIC_ENTITY_FEATURES
        for row in range(numeric.shape[0]):
            slots = [slot for slot in range(5)
                     if numeric[row, start + slot * SEMANTIC_ENTITY_FEATURES] > 0.5]
            if slots:
                slot = slots[0]
                change(row, start + slot * SEMANTIC_ENTITY_FEATURES + 2,
                       f"shop[{slot}].cost/5")
    elif group == "board_quality":
        for name in ("board_quality_score", "board_positional_score"):
            for row in range(numeric.shape[0]):
                change(row, names[name], name)
    elif group == "temporal_context":
        for name in ("round/50",):
            for row in range(numeric.shape[0]):
                change(row, names[name], name)
        index = names["board_move_age[0:28]/10"]
        for row in range(numeric.shape[0]):
            change(row, index, "board_move_age[0]/10")
    else:
        raise ValueError(f"Unknown intervention group: {group}")

    result = dict(state)
    result["numeric"] = numeric
    result["items"] = semantic_item_state_tensors(numeric)
    return result, changes


def _type_row(items):
    for item in items:
        if item.get("head") == "type":
            return item
    raise RuntimeError("Missing action-type policy diagnostics.")


def _compare(before, after, changes, row, group, player_id):
    if before["pre_mask_logits"] is None or after["pre_mask_logits"] is None:
        raise RuntimeError("Pre-mask logits are required for counterfactual comparison.")
    if before["mask"] != after["mask"]:
        raise RuntimeError("Native action masks changed during a semantic intervention.")
    logits_a, logits_b = before["pre_mask_logits"], after["pre_mask_logits"]
    probs_a, probs_b = before["probabilities"], after["probabilities"]
    abs_logits = [abs(a - b) for a, b in zip(logits_a, logits_b)]
    rel_logits = [delta / max(abs(a), 1e-8) for delta, a in zip(abs_logits, logits_a)]
    abs_probs = [abs(a - b) for a, b in zip(probs_a, probs_b)]
    return {
        "player_id": int(player_id), "intervention": group,
        "changed_features": [item for item in changes if item["row"] == row],
        "mask_unchanged": True,
        "baseline": {
            "action_type": int(before["selected"]),
            "action_name": ACTION_NAMES.get(int(before["selected"]), "unknown"),
            "pre_mask_logits": logits_a, "post_mask_logits": before["logits"],
            "probabilities": probs_a, "entropy_nats": float(before["entropy_nats"]),
        },
        "counterfactual": {
            "action_type": int(after["selected"]),
            "action_name": ACTION_NAMES.get(int(after["selected"]), "unknown"),
            "pre_mask_logits": logits_b, "post_mask_logits": after["logits"],
            "probabilities": probs_b, "entropy_nats": float(after["entropy_nats"]),
        },
        "max_absolute_logit_delta": max(abs_logits, default=0.0),
        "max_relative_logit_delta": max(rel_logits, default=0.0),
        "max_absolute_probability_delta": max(abs_probs, default=0.0),
        "action_type_changed": int(before["selected"]) != int(after["selected"]),
        "numerical_distribution_changed": any(value > 1e-8 for value in abs_probs),
    }


def _load_policy(path, observation, catalog):
    payload = torch.load(path, map_location="cpu", weights_only=False)
    if not isinstance(payload, dict) or not isinstance(payload.get("policy"), dict):
        raise ValueError("Checkpoint must contain the native PPO policy state dict.")
    state = payload["policy"]
    model = TFTPolicy(int(observation.shape[-1]), ACTION_DIMS,
                      semantic_vocab_size=catalog_identity(catalog)["vocab_size"])
    _validate_checkpoint_observation_dimensions(payload, observation, model)
    _validate_viewer_checkpoint_payload(payload, state, catalog, model.state_dict())
    model.load_state_dict(state, strict=True)
    model.eval()
    for parameter in model.parameters():
        parameter.requires_grad_(False)
    return model, payload


def run_audit(checkpoint, seed, max_snapshots, output):
    if not checkpoint.is_file():
        raise FileNotFoundError(checkpoint)
    if max_snapshots < 1:
        raise ValueError("max_snapshots must be >= 1")
    digest = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    lobby = CppTFTLobbyWrapper(seed=seed)
    records = []
    try:
        observations = np.asarray(lobby.reset(seed=seed), dtype=np.float32)
        if observations.shape[0] != 8:
            raise ValueError(f"Unexpected native observations: {observations.shape}")
        catalog = lobby.get_champion_id_map()
        if not isinstance(catalog, dict) or not catalog:
            raise RuntimeError("Native champion catalog is unavailable.")
        model, payload = _load_policy(checkpoint, observations, catalog)
        lineage = payload.get("checkpoint_contract", {})
        lineage_hash = lineage.get("sha256") if isinstance(lineage, dict) else None
        global_names = build_semantic_state_checkpoint_contract(catalog)["contract"]["global_features"]
        recurrent = torch.zeros((8, model.recurrent_hidden_size), dtype=torch.float32)
        groups = ("economy_and_interest", "actions_taken_this_round",
                  "shop_unit_cost", "board_quality", "temporal_context")

        for step in range(max_snapshots):
            if getattr(lobby, "finished", False):
                break
            masks = lobby.get_action_masks()
            alive = [i for i, player in enumerate(lobby.players)
                     if getattr(player, "alive", True) and not getattr(player, "eliminated", False)]
            if not alive:
                break
            state = native_semantic_state_for_players(lobby, alive, catalog, torch.device("cpu"))
            obs = torch.as_tensor(observations[alive], dtype=torch.float32)
            mask_batch = as_mask_batch(masks, alive, torch.device("cpu"))
            incoming = recurrent[alive].clone()
            with torch.inference_mode():
                base = model.get_action_and_value_with_diagnostics(
                    obs, masks=mask_batch, deterministic=True, semantic_state=state,
                    recurrent_state=incoming, return_recurrent_state=True)
            actions, _, _, _, base_diag, next_recurrent = base
            for row, player_id in enumerate(alive):
                recurrent[player_id] = next_recurrent[row]
            base_types = [_type_row(items) for items in base_diag]

            for group in groups:
                changed_state, changes = _intervene(state, group, global_names)
                with torch.inference_mode():
                    counter = model.get_action_and_value_with_diagnostics(
                        obs, masks=mask_batch, deterministic=True,
                        semantic_state=changed_state, recurrent_state=incoming,
                        return_recurrent_state=True)
                for row, player_id in enumerate(alive):
                    records.append({
                        "seed": int(seed), "step": int(step),
                        "semantic_projection_hash": state["hashes"][row],
                        **_compare(base_types[row], _type_row(counter[4][row]),
                                   changes, row, group, player_id),
                    })
            action_by_player = {i: [6, 0, 0, 0, 0, 0] for i in range(8)}
            action_values = actions.detach().cpu().numpy()
            for row, player_id in enumerate(alive):
                action_by_player[player_id] = [int(value) for value in action_values[row]]
            observations, _, done, _ = lobby.step([
                action_dict(action_by_player[i]) for i in range(8)
            ])
            observations = np.asarray(observations, dtype=np.float32)
            if done:
                break
    finally:
        lobby.close()

    summary = {
        "comparisons": len(records),
        "numerical_distribution_changes": sum(r["numerical_distribution_changed"] for r in records),
        "action_type_changes": sum(r["action_type_changed"] for r in records),
        "groups": sorted({r["intervention"] for r in records}),
    }
    result = {
        "schema_version": 1,
        "contract_id": "tft.ppo.counterfactual-policy-distribution.v1",
        "checkpoint_sha256": digest, "checkpoint_lineage_sha256": lineage_hash,
        "seed": int(seed), "max_snapshots": int(max_snapshots),
        "evaluation_mode": "inference_only_controlled_input_interventions",
        "recurrent_state": "same incoming GRU state for baseline and intervention",
        "action_count_limitation": (
            "actions_taken_this_round is aggregate; the current semantic contract "
            "does not expose a reroll-specific counter."
        ),
        "records": records, "summary": summary,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    markdown = [
        "# PPO counterfactual policy distribution", "",
        f"- Checkpoint SHA-256: {digest}",
        f"- Checkpoint lineage SHA-256: {lineage_hash or 'unavailable'}",
        f"- Seed: {seed}", f"- Comparisons: {summary['comparisons']}",
        f"- Numerical distribution changes: {summary['numerical_distribution_changes']}",
        f"- Action-type changes: {summary['action_type_changes']}", "",
        "## By intervention", "",
    ]
    for group in summary["groups"]:
        rows = [r for r in records if r["intervention"] == group]
        changed = sum(r["numerical_distribution_changed"] for r in rows)
        markdown.append(f"- {group}: {changed}/{len(rows)} distributions changed")
    markdown.extend([
        "", "## Interpretation limits", "",
        "- Feature edits are controlled interventions derived from real snapshots, not observed match states.",
        "- Numerical sensitivity does not prove strategic coherence or learned competence.",
        "- Action count is aggregate; reroll-specific sensitivity cannot be isolated in the current contract.",
        "- This script runs only on explicit invocation and never updates policy weights.",
    ])
    markdown_path = output.with_suffix(".md")
    markdown_path.write_text("\n".join(markdown) + "\n", encoding="utf-8")
    return result, markdown_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", required=True, type=Path)
    parser.add_argument("--seed", type=int, default=20261222)
    parser.add_argument("--max-snapshots", type=int, default=8)
    parser.add_argument("--output", type=Path, default=Path("reports/policy_counterfactual.json"))
    args = parser.parse_args()
    result, markdown = run_audit(args.checkpoint, args.seed, args.max_snapshots, args.output)
    print(json.dumps(result["summary"], ensure_ascii=False, indent=2))
    print(f"JSON: {args.output}")
    print(f"Markdown: {markdown}")


if __name__ == "__main__":
    main()
