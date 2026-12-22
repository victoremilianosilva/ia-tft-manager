#!/usr/bin/env python3
"""End-to-end profiler for the native TFT PPO training pipeline.

Runs a fresh, isolated training lineage and records inclusive timings for:
Engine/pybind calls, wrapper, vector dispatch, semantic projection/alignment,
policy inference, rollout storage, GAE, PPO update/loss, and optimizer steps.
Also records tracemalloc peak, process RSS/CPU, runtime versions and git revision.

This is an instrumentation run, not a policy-quality benchmark. Use the same
machine, catalogs, seed and configuration when comparing revisions.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import ctypes
import inspect
import json
import os
import platform
import statistics
import subprocess
import sys
import time
import tracemalloc
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


class Profiler:
    def __init__(self):
        self.reset_run()
        self.started = time.perf_counter()

    def reset_run(self):
        self.samples = defaultdict(list)
        self.calls = defaultdict(int)
        self.counters = defaultdict(int)
        self.functional_hashers = defaultdict(hashlib.sha256)
        self.functional_counts = defaultdict(int)
        self.functional_rows = 0
        self.native_hash_rows = []
        self.rollout_buffer = None
        # Detached scalar counts are transferred to CPU only when the run report
        # is finalized, avoiding a per-decision CUDA synchronization.
        self.composition_candidate_mask_samples = []
        self.composition_candidate_input_samples = []
        self.strategy_decision_row_samples = []
        self.composition_sampler_samples = []
        self.started = time.perf_counter()

    def digest_text(self, name, value):
        if value is None:
            return
        payload = str(value).encode("utf-8")
        digest = self.functional_hashers[name]
        digest.update(name.encode("utf-8") + b"\\0")
        digest.update(len(payload).to_bytes(8, "little"))
        digest.update(payload)
        self.functional_counts[name] += 1

    def digest_value(self, name, value):
        if value is None:
            return
        if hasattr(value, "detach") and hasattr(value, "contiguous"):
            value = value.detach().cpu().contiguous().numpy()
        if hasattr(value, "dtype") and hasattr(value, "shape") and hasattr(value, "tobytes"):
            try:
                array = value if value.flags.c_contiguous else value.copy(order="C")
            except AttributeError:
                array = value
            digest = self.functional_hashers[name]
            digest.update(name.encode("utf-8") + b"\\0")
            digest.update(str(array.dtype).encode("ascii") + b"\\0")
            digest.update(json.dumps(list(array.shape), separators=(",", ":")).encode("ascii"))
            digest.update(array.tobytes())
            self.functional_counts[name] += 1
            return
        self.digest_text(name, json.dumps(value, sort_keys=True, default=str))

    def functional_report(self):
        return {
            name: {
                "sha256": digest.hexdigest(),
                "items": int(self.functional_counts.get(name, 0)),
            }
            for name, digest in sorted(self.functional_hashers.items())
        }

    def count(self, name, value):
        self.counters[name] += int(value)

    def counter_report(self):
        return {name: int(value) for name, value in sorted(self.counters.items())}

    def measure(self, name, fn, *args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            self.samples[name].append((time.perf_counter() - start) * 1000.0)
            self.calls[name] += 1

    def wrap(self, owner, attribute, metric, *, descriptor=None):
        if descriptor == "classmethod":
            original = owner.__dict__[attribute].__func__

            def wrapped(cls, *args, **kwargs):
                return self.measure(metric, original, cls, *args, **kwargs)

            setattr(owner, attribute, classmethod(wrapped))
        else:
            original = getattr(owner, attribute)

            def wrapped(*args, **kwargs):
                return self.measure(metric, original, *args, **kwargs)
            setattr(owner, attribute, wrapped)
        return original

    @staticmethod
    def summarize(values):
        if not values:
            return {"calls": 0, "total_ms": 0.0, "mean_ms": 0.0,
                    "median_ms": 0.0, "p95_ms": 0.0, "p99_ms": 0.0,
                    "min_ms": 0.0, "max_ms": 0.0}
        ordered = sorted(values)

        def pct(q):
            return ordered[min(len(ordered) - 1, round((len(ordered) - 1) * q))]

        return {
            "calls": len(values),
            "total_ms": round(sum(values), 3),
            "mean_ms": round(statistics.fmean(values), 3),
            "median_ms": round(statistics.median(values), 3),
            "p95_ms": round(pct(0.95), 3),
            "p99_ms": round(pct(0.99), 3),
            "min_ms": round(min(values), 3),
            "max_ms": round(max(values), 3),
        }

    def report(self):
        return {name: self.summarize(values)
                for name, values in sorted(self.samples.items())}

    def composition_candidate_mask_report(self):
        samples = self.composition_candidate_mask_samples
        if not samples:
            empty_summary = {
                "calls": 0,
                "candidate_count": 0,
                "legal_candidate_count": 0,
                "weighted_legal_density_pct": None,
                "mean_call_density_pct": None,
                "median_call_density_pct": None,
                "p95_call_density_pct": None,
                "compact_path_calls": 0,
                "dense_path_calls": 0,
                "density_buckets": {},
            }
            return {"overall": empty_summary, "by_option_count": {}}

        import torch

        def summarize(group):
            if not group:
                return {
                    "calls": 0,
                    "candidate_count": 0,
                    "legal_candidate_count": 0,
                    "weighted_legal_density_pct": None,
                    "mean_call_density_pct": None,
                    "median_call_density_pct": None,
                    "p95_call_density_pct": None,
                    "compact_path_calls": 0,
                    "dense_path_calls": 0,
                    "density_buckets": {},
                }
            legal_counts = torch.stack([sample[0] for sample in group]).cpu().tolist()
            totals = [sample[1] for sample in group]
            densities = [
                100.0 * legal / total for legal, total in zip(legal_counts, totals)
            ]
            ordered = sorted(densities)

            def percentile(values, q):
                return values[min(len(values) - 1, round((len(values) - 1) * q))]

            buckets = {
                "lt_50_pct": 0,
                "50_to_75_pct": 0,
                "75_to_90_pct": 0,
                "90_to_95_pct": 0,
                "gte_95_pct": 0,
            }
            for density in densities:
                if density < 50.0:
                    buckets["lt_50_pct"] += 1
                elif density < 75.0:
                    buckets["50_to_75_pct"] += 1
                elif density < 90.0:
                    buckets["75_to_90_pct"] += 1
                elif density < 95.0:
                    buckets["90_to_95_pct"] += 1
                else:
                    buckets["gte_95_pct"] += 1

            total_candidates = sum(totals)
            total_legal = sum(legal_counts)
            return {
                "calls": len(group),
                "candidate_count": int(total_candidates),
                "legal_candidate_count": int(total_legal),
                "weighted_legal_density_pct": round(
                    100.0 * total_legal / total_candidates, 3
                ) if total_candidates else None,
                "mean_call_density_pct": round(statistics.fmean(densities), 3),
                "median_call_density_pct": round(statistics.median(densities), 3),
                "p95_call_density_pct": round(percentile(ordered, 0.95), 3),
                "compact_path_calls": sum(density < 95.0 for density in densities),
                "dense_path_calls": sum(density >= 95.0 for density in densities),
                "density_buckets": buckets,
            }

        grouped = {}
        for option_count in sorted({sample[2] for sample in samples}):
            label = f"options_{option_count}"
            grouped[label] = summarize([
                sample for sample in samples if sample[2] == option_count
            ])
        return {
            "overall": summarize(samples),
            "by_option_count": grouped,
        }

    def composition_candidate_flow_report(self):
        import torch

        inputs = self.composition_candidate_input_samples
        mask_rows = (
            torch.stack([sample[5] for sample in inputs]).cpu().tolist()
            if inputs else []
        )
        option_counts = {}
        for sample in inputs:
            for count in sample[4]:
                key = f"options_{count}"
                option_counts[key] = option_counts.get(key, 0) + 1

        sampler_samples = self.composition_sampler_samples
        sampler_legal = (
            torch.stack([sample[1] for sample in sampler_samples]).cpu().tolist()
            if sampler_samples else []
        )
        return {
            "projection_batches": len(inputs),
            "player_rows": sum(sample[0] for sample in inputs),
            "sidecar_sets_present": sum(sample[1] for sample in inputs),
            "sidecar_sets_valid": sum(sample[2] for sample in inputs),
            "candidate_options_total": sum(sample[3] for sample in inputs),
            "candidate_option_count_distribution": dict(sorted(option_counts.items())),
            "semantic_mask_rows_with_candidates": int(sum(mask_rows)),
            "strategy_decision_batches": len(self.strategy_decision_row_samples),
            "strategy_decision_rows": int(sum(self.strategy_decision_row_samples)),
            "composition_decision_batches": len(sampler_samples),
            "composition_decision_rows": int(sum(sample[0] for sample in sampler_samples)),
            "composition_sampler_candidate_slots": int(sum(sample[2] for sample in sampler_samples)),
            "composition_sampler_legal_candidates": int(sum(sampler_legal)),
        }

    def recurrent_report(self):
        forward = self.summarize(
            self.samples.get("policy.gru_cell_forward_autograd", [])
        )
        no_grad_forward = self.summarize(
            self.samples.get("policy.gru_cell_forward_no_grad", [])
        )
        backward = self.summarize(self.samples.get("policy.gru_cell_backward", []))
        forward_total = float(forward["total_ms"])
        backward_total = float(backward["total_ms"])
        measured_total = forward_total + backward_total
        return {
            "gru_cell_forward_autograd": forward,
            "gru_cell_forward_no_grad": no_grad_forward,
            "gru_cell_backward": backward,
            "measured_autograd_forward_plus_backward_ms": round(measured_total, 3),
            "backward_share_pct": (
                round(100.0 * backward_total / measured_total, 2)
                if measured_total > 0 else None
            ),
            "note": (
                "Forward is split by torch.is_grad_enabled. Backward is measured "
                "per GRUCell autograd node, from output-gradient arrival to "
                "completion of gradients for differentiable inputs. The ratio "
                "uses only autograd-enabled forward plus measured GRUCell backward."
            ),
        }


class NativeCallProxy:
    """Transparent proxy that times calls crossing the pybind object boundary."""
    def __init__(self, target, profiler):
        object.__setattr__(self, "_target", target)
        object.__setattr__(self, "_profiler", profiler)
        set_metrics_enabled = getattr(target, "set_strategic_profile_metrics_enabled", None)
        read_metrics = getattr(target, "get_strategic_profile_capture_metrics", None)
        reset_metrics = getattr(target, "reset_strategic_profile_capture_metrics", None)
        if not callable(set_metrics_enabled) or not callable(read_metrics) or not callable(reset_metrics):
            raise RuntimeError(
                "Native strategic-profile benchmark instrumentation is unavailable on "
                f"{type(target).__name__}; refusing to emit a benchmark without native counters."
            )
        set_metrics_enabled(True)
        reset_metrics()
        initial = dict(read_metrics())
        required = (
            "calls", "total_nanoseconds", "before_calls", "before_nanoseconds",
            "after_calls", "after_nanoseconds", "candidate_evaluations",
            "trait_recalculations", "lobbies",
        )
        missing = [name for name in required if name not in initial]
        if missing:
            raise RuntimeError(
                "Native strategic-profile metrics returned an incomplete schema: "
                + ", ".join(missing)
            )
        object.__setattr__(self, "_last_strategic_metrics", initial)

    def __getattr__(self, name):
        value = getattr(self._target, name)
        if not callable(value):
            return value

        def call(*args, **kwargs):
            result = self._profiler.measure("binding." + name, value, *args, **kwargs)
            # LobbyVectorEnv executes the native batch API, not per-engine step().
            if name in ("step", "step_array_autoreset"):
                read_metrics = getattr(self._target, "get_strategic_profile_capture_metrics", None)
                if callable(read_metrics):
                    current = dict(read_metrics())
                    previous = self._last_strategic_metrics
                    metric_names = ("calls", "total_nanoseconds", "before_calls", "before_nanoseconds",
                                    "after_calls", "after_nanoseconds", "candidate_evaluations",
                                    "trait_recalculations")
                    for key in metric_names:
                        delta = int(current.get(key, 0)) - int(previous.get(key, 0))
                        if delta < 0:
                            raise RuntimeError(
                                f"Native strategic-profile counter {key} moved backwards."
                            )
                        # Preserve explicit zeroes so missing data can never be
                        # confused with a measured zero in the exported report.
                        self._profiler.count("native.strategic_profile." + key, delta)

                    previous_lobbies = {
                        int(row["lobby_index"]): row
                        for row in previous.get("lobbies", [])
                    }
                    current_lobbies = current.get("lobbies")
                    if not isinstance(current_lobbies, (list, tuple)):
                        raise RuntimeError("Native strategic-profile metrics omitted per-lobby counters.")
                    for lobby_row in current_lobbies:
                        lobby_index = int(lobby_row["lobby_index"])
                        previous_row = previous_lobbies.get(lobby_index, {})
                        for key in metric_names:
                            if key not in lobby_row:
                                continue
                            delta = int(lobby_row[key]) - int(previous_row.get(key, 0))
                            if delta < 0:
                                raise RuntimeError(
                                    f"Native strategic-profile lobby {lobby_index} counter {key} moved backwards."
                                )
                            self._profiler.count(
                                f"native.strategic_profile.lobby_{lobby_index}.{key}", delta
                            )

                    for phase, time_key, calls_key in (
                        ("capture", "total_nanoseconds", "calls"),
                        ("before", "before_nanoseconds", "before_calls"),
                        ("after", "after_nanoseconds", "after_calls"),
                    ):
                        elapsed = int(current.get(time_key, 0)) - int(previous.get(time_key, 0))
                        calls = int(current.get(calls_key, 0)) - int(previous.get(calls_key, 0))
                        if elapsed > 0 and calls > 0:
                            # Native exposes cumulative totals per step; distribute the
                            # elapsed time evenly so report calls/total remain coherent.
                            average_ms = elapsed / 1_000_000.0 / calls
                            self._profiler.samples["native.strategic_profile." + phase].extend(
                                [average_ms] * calls
                            )
                            self._profiler.calls["native.strategic_profile." + phase] += calls
                    object.__setattr__(self, "_last_strategic_metrics", current)
            return result
        return call

    def __setattr__(self, name, value):
        setattr(self._target, name, value)


def recurrent_sequence_compile_report(policy):
    """Report requested and actually selected recurrent sequence replay path."""
    requested = bool(getattr(policy, "recurrent_sequence_compile_enabled", False))
    failed = bool(getattr(policy, "_recurrent_sequence_compile_failed", False))
    compiled_callable = getattr(policy, "_compiled_recurrent_sequence", None) is not None
    if not requested:
        effective_path = "eager_disabled"
    elif failed:
        effective_path = "eager_fallback"
    elif compiled_callable:
        effective_path = "compiled"
    else:
        effective_path = "requested_not_exercised"
    return {
        "requested": requested,
        "compile_failed": failed,
        "compiled_callable_initialized": compiled_callable,
        "effective_path": effective_path,
    }


def git_revision():
    configured = os.environ.get("TFT_PROFILE_REVISION")
    if configured:
        return configured
    try:
        return subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, check=True,
            capture_output=True, text=True, timeout=5,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def process_memory():
    result = {}
    try:
        import psutil
        process = psutil.Process()
        info = process.memory_info()
        result["rss_bytes"] = int(info.rss)
        result["vms_bytes"] = int(info.vms)
    except (ImportError, OSError):
        result["rss_bytes"] = None
        result["vms_bytes"] = None
    try:
        import resource
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        result["peak_rss_platform_units"] = int(peak)
        result["peak_rss_units"] = "bytes" if sys.platform == "darwin" else "KiB"
    except (ImportError, OSError):
        result["peak_rss_platform_units"] = None
        result["peak_rss_units"] = None
    try:
        class Mallinfo2(ctypes.Structure):
            _fields_ = [
                (name, ctypes.c_size_t)
                for name in (
                    "arena", "ordblks", "smblks", "hblks", "hblkhd",
                    "usmblks", "fsmblks", "uordblks", "fordblks", "keepcost",
                )
            ]

        libc = ctypes.CDLL(None)
        mallinfo2 = libc.mallinfo2
        mallinfo2.restype = Mallinfo2
        native_heap = mallinfo2()
        result["native_heap_used_bytes"] = int(native_heap.uordblks + native_heap.hblkhd)
        result["native_heap_free_bytes"] = int(native_heap.fordblks)
        result["native_heap_free_chunks"] = int(native_heap.ordblks)
    except (AttributeError, OSError, TypeError):
        result["native_heap_used_bytes"] = None
        result["native_heap_free_bytes"] = None
        result["native_heap_free_chunks"] = None
    return result



def instrument_native_batch_manager(vector_env, profiler):
    """Attach native metric collection to the aggregate manager used by vector steps."""
    target = getattr(vector_env, "_batch_manager", None)
    if target is None:
        raise RuntimeError(
            "LobbyVectorEnv has no native batch manager; refusing to emit "
            "a benchmark without native strategic-profile counters."
        )
    proxy = NativeCallProxy(target, profiler)
    vector_env._batch_manager = proxy
    return proxy

def install_instrumentation(profiler, torch_profiler_holder=None):
    import numpy as np
    import torch
    import trainer as trainer_module
    import cpp_lobby_env
    import vector_lobby_env
    import semantic_observation
    from cpp_lobby_env import CppTFTLobbyWrapper
    from vector_lobby_env import LobbyVectorEnv
    from rollout import RolloutBuffer
    from ppo import PPOTrainer
    from policy import TFTPolicy
    from temporal_reward import TemporalAttributionLedger
    from action_efficiency import ActionEfficiencyAuditor

    try:
        from native_ppo_input import NativePPOInputBatch
    except ImportError:
        NativePPOInputBatch = None

    def wrap_if(owner, attribute, metric):
        if not hasattr(owner, attribute):
            return
        raw = getattr(owner, "__dict__", {}).get(attribute)
        descriptor = "classmethod" if isinstance(raw, classmethod) else None
        profiler.wrap(owner, attribute, metric, descriptor=descriptor)

    # Keep per-lobby wrappers unproxied: strategic-profile counters belong to
    # the aggregate LobbyBatchManager, not to each individual TFTLobby engine.
    original_init = CppTFTLobbyWrapper.__init__

    def profiled_init(self, *args, **kwargs):
        profiler.measure("wrapper.initialize", original_init, self, *args, **kwargs)

    CppTFTLobbyWrapper.__init__ = profiled_init

    # LobbyVectorEnv owns the exact manager used by the Trainer hot path.
    # Install instrumentation after construction and before Trainer performs
    # its initial vector reset.
    original_vector_init = LobbyVectorEnv.__init__

    def profiled_vector_init(self, *args, **kwargs):
        profiler.measure(
            "vector.initialize", original_vector_init, self, *args, **kwargs
        )
        instrument_native_batch_manager(self, profiler)

    LobbyVectorEnv.__init__ = profiled_vector_init

    wrap_if(CppTFTLobbyWrapper, "step", "wrapper.step")
    wrap_if(CppTFTLobbyWrapper, "reset", "wrapper.reset")
    wrap_if(CppTFTLobbyWrapper, "_copy_native_state_snapshot",
            "wrapper.snapshot_validation")
    wrap_if(CppTFTLobbyWrapper, "_consume_step_result",
            "wrapper.consume_step_result")
    wrap_if(LobbyVectorEnv, "step", "vector.step_total")
    wrap_if(LobbyVectorEnv, "reset", "vector.reset_total")
    wrap_if(LobbyVectorEnv, "get_anti_loop_metrics", "native.anti_loop_metrics")
    wrap_if(RolloutBuffer, "compute_returns_and_advantages", "rollout.gae")
    wrap_if(RolloutBuffer, "normalize_advantages", "rollout.normalize_advantages")
    # Separate recurrent minibatch construction from the PPO update. This timing
    # includes lazy generator consumption while PPO iterates the batches.
    wrap_if(RolloutBuffer, "get_recurrent_batches", "rollout.recurrent_batches")

    original_ppo_update = PPOTrainer.update

    def profiled_ppo_update(self, *args, **kwargs):
        with torch.profiler.record_function("tft.ppo.update"):
            result = profiler.measure("ppo.update_total", original_ppo_update, self, *args, **kwargs)
        active = (torch_profiler_holder or {}).get("active")
        if active is not None:
            active.step()
        return result

    PPOTrainer.update = profiled_ppo_update
    wrap_if(PPOTrainer, "compute_loss", "ppo.compute_loss")
    wrap_if(TFTPolicy, "encode", "policy.encode")
    wrap_if(TFTPolicy, "_candidate_features", "policy.candidate_features")
    wrap_if(TFTPolicy, "_item_state_features", "policy.item_state_features")
    wrap_if(TFTPolicy, "_critic_value", "policy.critic_value")
    # Compiling GRUCell.forward together with profiler tensor hooks would introduce
    # graph breaks and distort the compiled path. In compile mode, use inclusive
    # policy/PPO timings instead of per-node hook instrumentation.
    if os.environ.get("TFT_GRU_COMPILE", "0").strip().lower() not in {"1", "true", "yes", "on"}:
        # Measure each GRUCell forward and its local autograd backward node.
        # Tensor hooks bracket the node: output-gradient arrival starts the timer;
        # completion of gradients for differentiable inputs stops it. This keeps
        # recurrent BPTT separate from encoder/head/optimizer backward work.
        original_gru_forward = torch.nn.GRUCell.forward
    
        def profiled_gru_forward(self, input, hx=None):
            forward_metric = (
                "policy.gru_cell_forward_autograd"
                if torch.is_grad_enabled()
                else "policy.gru_cell_forward_no_grad"
            )
            output = profiler.measure(
                forward_metric, original_gru_forward, self, input, hx
            )
            # Preserve the historical aggregate metric for existing comparisons.
            profiler.samples["policy.gru_cell"].append(
                profiler.samples[forward_metric][-1]
            )
            profiler.calls["policy.gru_cell"] += 1
            if not torch.is_grad_enabled() or not output.requires_grad:
                return output
    
            differentiable_inputs = []
            for tensor in (input, hx):
                if (
                    tensor is not None
                    and getattr(tensor, "requires_grad", False)
                    and all(tensor is not existing for existing in differentiable_inputs)
                ):
                    differentiable_inputs.append(tensor)
            if not differentiable_inputs:
                return output
    
            backward_state = {"started_at": None, "pending_inputs": len(differentiable_inputs)}
    
            def start_backward(gradient):
                backward_state["started_at"] = time.perf_counter()
                return gradient
    
            def finish_backward(gradient):
                backward_state["pending_inputs"] -= 1
                if (
                    backward_state["pending_inputs"] == 0
                    and backward_state["started_at"] is not None
                ):
                    elapsed_ms = (
                        time.perf_counter() - backward_state["started_at"]
                    ) * 1000.0
                    profiler.samples["policy.gru_cell_backward"].append(elapsed_ms)
                    profiler.calls["policy.gru_cell_backward"] += 1
                return gradient
    
            output.register_hook(start_backward)
            for tensor in differentiable_inputs:
                tensor.register_hook(finish_backward)
            return output
    
        torch.nn.GRUCell.forward = profiled_gru_forward
    
    wrap_if(TemporalAttributionLedger, "observe_rollout_transition",
            "audit.temporal_attribution")
    wrap_if(ActionEfficiencyAuditor, "observe", "audit.action_efficiency")
    wrap_if(TFTPolicy, "get_action", "policy.get_action")
    wrap_if(TFTPolicy, "get_action_and_value_with_entropy_diagnostics",
            "policy.get_action_with_diagnostics")
    wrap_if(TFTPolicy, "get_value", "policy.get_value")
    wrap_if(TFTPolicy, "evaluate_actions", "policy.evaluate_actions")

    original_strategy_sampler = TFTPolicy._sample_strategy_actions

    def profiled_strategy_sampler(self, recurrent_features, *args, **kwargs):
        profiler.strategy_decision_row_samples.append(int(recurrent_features.shape[0]))
        return profiler.measure(
            "policy.sample_strategy_actions", original_strategy_sampler,
            self, recurrent_features, *args, **kwargs,
        )

    TFTPolicy._sample_strategy_actions = profiled_strategy_sampler

    original_composition_sampler = TFTPolicy._sample_composition_actions

    def profiled_composition_sampler(
        self, recurrent_features, candidate_features, candidate_mask,
        selected_strategies, *args, **kwargs,
    ):
        profiler.composition_sampler_samples.append(
            (
                int(recurrent_features.shape[0]),
                candidate_mask.detach().sum(),
                int(candidate_mask.numel()),
                int(candidate_mask.shape[-1]),
            )
        )
        return profiler.measure(
            "policy.sample_composition_actions", original_composition_sampler,
            self, recurrent_features, candidate_features, candidate_mask,
            selected_strategies, *args, **kwargs,
        )

    TFTPolicy._sample_composition_actions = profiled_composition_sampler

    original_composition_candidate_logits = TFTPolicy._composition_candidate_logits

    def profiled_composition_candidate_logits(self, *args, **kwargs):
        candidate_mask = kwargs.get("candidate_mask")
        if candidate_mask is None and len(args) >= 4:
            candidate_mask = args[3]
        if (
            isinstance(candidate_mask, torch.Tensor)
            and candidate_mask.dtype == torch.bool
        ):
            profiler.composition_candidate_mask_samples.append(
                (
                    candidate_mask.detach().sum(),
                    int(candidate_mask.numel()),
                    int(candidate_mask.shape[-1]),
                )
            )
        return profiler.measure(
            "policy.composition_candidate_logits",
            original_composition_candidate_logits,
            self,
            *args,
            **kwargs,
        )

    TFTPolicy._composition_candidate_logits = profiled_composition_candidate_logits
    wrap_if(trainer_module.Trainer, "_actions_to_native_batch",
            "actions.prepare_native_batch")

    if NativePPOInputBatch is not None:
        original_from_projection = NativePPOInputBatch.from_projection.__func__

        def profiled_from_projection(cls, observations, packed_masks, projection, device):
            result = profiler.measure(
                "native.ppo_input.project", original_from_projection,
                cls, observations, packed_masks, projection, device,
            )
            sidecar = projection.get("composition_candidates")
            candidate_rows = []
            if isinstance(sidecar, (list, tuple)):
                for lobby_rows in sidecar:
                    if isinstance(lobby_rows, (list, tuple)):
                        candidate_rows.extend(lobby_rows)
            present_sets = [row for row in candidate_rows if isinstance(row, dict)]
            valid_sets = [
                row for row in present_sets
                if row.get("valid") is True and isinstance(row.get("options"), list)
            ]
            candidate_option_counts = tuple(len(row["options"]) for row in valid_sets)
            semantic_mask = result.semantic_state.get("composition_candidate_mask")
            mask_rows = (
                semantic_mask.any(dim=-1).sum().detach()
                if isinstance(semantic_mask, torch.Tensor)
                else torch.zeros((), dtype=torch.int64)
            )
            profiler.composition_candidate_input_samples.append(
                (
                    len(candidate_rows), len(present_sets), len(valid_sets),
                    sum(candidate_option_counts), candidate_option_counts, mask_rows,
                )
            )
            return result

        NativePPOInputBatch.from_projection = classmethod(profiled_from_projection)
        wrap_if(NativePPOInputBatch, "from_native_payload",
                "native.ppo_input.adapt")

    # Count the tensor payload copied into RolloutBuffer's preallocated storage.
    original_add = RolloutBuffer.add
    add_signature = inspect.signature(original_add)

    def tensor_nbytes(value):
        if value is None:
            return 0
        if hasattr(value, "numel") and hasattr(value, "element_size"):
            return int(value.numel()) * int(value.element_size())
        if isinstance(value, np.ndarray):
            return int(value.nbytes)
        return 0

    def profiled_rollout_add(self, *args, **kwargs):
        bound = add_signature.bind(self, *args, **kwargs)
        values = bound.arguments
        profiler.rollout_buffer = self
        metadata_for_trace = values.get("native_metadata")
        if hasattr(metadata_for_trace, "get"):
            for name in ("decision_hashes", "next_hashes"):
                rows = metadata_for_trace.get(name)
                if rows is not None and hasattr(rows, "__len__"):
                    profiler.native_hash_rows.extend(
                        (name, json.dumps(row, sort_keys=True, default=str)) for row in rows
                    )
            for name in ("decision_contract_hash", "next_contract_hash"):
                value = metadata_for_trace.get(name)
                if value is not None:
                    profiler.native_hash_rows.append(("semantic.contract_hash", str(value)))
        profiler.functional_rows += 1
        copied = sum(
            tensor_nbytes(values.get(name))
            for name in ("obs", "actions", "logprobs", "rewards", "dones", "values",
                         "trajectory_valid", "optimization_valid")
        )
        masks = values.get("masks_dict")
        if hasattr(masks, "items"):
            copied += sum(tensor_nbytes(value) for _, value in masks.items())
        semantic_state = values.get("semantic_state")
        if hasattr(semantic_state, "get"):
            copied += tensor_nbytes(semantic_state.get("numeric"))
            copied += tensor_nbytes(semantic_state.get("champion_ids"))
            item_state = semantic_state.get("items")
            if hasattr(item_state, "get"):
                copied += tensor_nbytes(item_state.get("trait_ids"))
        profiler.count("rollout.tensor_bytes_copied", copied)

        with torch.profiler.record_function("tft.rollout.add"):
            return profiler.measure("rollout.add", original_add, self, *args, **kwargs)

    RolloutBuffer.add = profiled_rollout_add

    # Count the native-owned batch carrier arrays returned by the C++ producer.
    original_native_batch = getattr(LobbyVectorEnv, "native_ppo_input", None)
    if callable(original_native_batch):
        def profiled_native_batch(self, *args, **kwargs):
            with torch.profiler.record_function("tft.native.ppo_input.batch"):
                payload = profiler.measure(
                    "native.ppo_input.batch", original_native_batch,
                    self, *args, **kwargs
                )
            if isinstance(payload, dict):
                carriers = []
                for name in (
                    "observations", "action_masks", "rewards", "action_rewards",
                    "combat_rewards", "placement_rewards", "dones", "lobby_done",
                ):
                    value = payload.get(name)
                    if isinstance(value, np.ndarray):
                        carriers.append(value)
                projection = payload.get("semantic_projection")
                if hasattr(projection, "get"):
                    for name in ("numeric", "champion_ids", "trait_ids"):
                        value = projection.get(name)
                        if isinstance(value, np.ndarray):
                            carriers.append(value)
                profiler.count("native.transport_buffer_count", len(carriers))
                profiler.count(
                    "native.transport_buffer_bytes",
                    sum(int(value.nbytes) for value in carriers),
                )
            return payload
        LobbyVectorEnv.native_ppo_input = profiled_native_batch

    # Optional hooks allow this same profiler file to run unchanged against
    # the 573-1 baseline, the immediately previous temporal stage, and 590.
    wrap_if(trainer_module, "build_semantic_batch", "semantic.build_batch")
    wrap_if(trainer_module, "project_semantic_batch", "semantic.project_batch")
    wrap_if(trainer_module, "validate_semantic_batch_alignment",
            "semantic.validate_alignment")
    wrap_if(semantic_observation, "project_native_player_state",
            "semantic.project_player")
    wrap_if(cpp_lobby_env, "build_action_outcome_events",
            "outcomes.build_factual_events")

    # Deepcopy is looked up through the shared copy module by all participating
    # modules. Count/time it without inspecting or mutating copied values.
    original_deepcopy = copy.deepcopy

    def timed_deepcopy(*args, **kwargs):
        return profiler.measure("python.deepcopy", original_deepcopy, *args, **kwargs)

    copy.deepcopy = timed_deepcopy

    return torch


def state_dict_sha256(state_dict):
    digest = hashlib.sha256()
    for name, tensor in sorted(state_dict.items()):
        value = tensor.detach().cpu().contiguous()
        digest.update(name.encode("utf-8"))
        digest.update(str(value.dtype).encode("ascii"))
        digest.update(json.dumps(list(value.shape), separators=(",", ":")).encode("ascii"))
        digest.update(value.numpy().tobytes())
    return digest.hexdigest()


def command_version(command):
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True, timeout=10)
        return result.stdout.splitlines()[0] if result.stdout else None
    except (OSError, subprocess.SubprocessError, IndexError):
        return None


def summarize_profiler_stacks(events, operator_names, limit=10, max_frames=12):
    """Summarize stack-grouped PyTorch events for selected operators.

    Pass events from profiler.key_averages(group_by_stack_n=max_frames).
    PyTorch's grouped event carries the aggregated call count and CPU time;
    reading raw events() does not reliably expose populated stacks across
    supported profiler backends/versions.
    """
    rows = []
    for event in events:
        name = str(getattr(event, "key", getattr(event, "name", "")))
        if name not in operator_names:
            continue
        stack = getattr(event, "stack", None) or ()
        if not stack:
            continue
        # Exclude stacks that identify a concrete Python source file outside
        # the PPO policy/trainer, but keep opaque/deep frames when the profiler
        # backend does not expose source-file context.
        normalized_stack = [
            str(frame).replace("\\", "/").lower() for frame in stack
        ]
        has_source_context = any(".py" in frame for frame in normalized_stack)
        has_ppo_context = any(
            "policy.py" in frame or "trainer.py" in frame
            for frame in normalized_stack
        )
        if has_source_context and not has_ppo_context:
            continue
        rows.append({
            "operator": name,
            "calls": int(getattr(event, "count", 1) or 1),
            "self_cpu_time_us": round(float(
                getattr(event, "self_cpu_time_total", 0.0) or 0.0
            ), 3),
            "stack": [str(frame) for frame in stack[:max_frames]],
        })
    rows.sort(key=lambda row: row["self_cpu_time_us"], reverse=True)
    return rows[:limit]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True,
                        help="New, empty directory for this isolated run.")
    parser.add_argument("--report", type=Path, default=None)
    parser.add_argument("--seed", type=int, default=20261124)
    parser.add_argument("--repeats", type=int, default=1,
                        help="Independent deterministic seeds per lobby count.")
    parser.add_argument("--updates", type=int, default=2)
    parser.add_argument("--lobbies", type=int, nargs="+", default=[1, 2, 4])
    parser.add_argument("--rollout-steps", type=int, default=8)
    parser.add_argument("--batch-size", type=int, default=128)
    parser.add_argument("--ppo-epochs", type=int, default=2)
    parser.add_argument("--device", choices=("cpu", "cuda", "auto"), default="cpu",
                        help="Execution device; use cuda on the NVIDIA gaming PC.")
    parser.add_argument("--no-compile-gru", action="store_true",
                        help="Disable the default torch.compile path and profile eager GRUCell.")
    parser.add_argument("--gru-compile-mode",
                        choices=("default", "reduce-overhead", "max-autotune",
                                 "max-autotune-no-cudagraphs"),
                        default="default")
    parser.add_argument("--sequence-compile", action="store_true",
                        help="Opt in to torch.compile for recurrent sequence replay.")
    parser.add_argument("--sequence-compile-mode",
                        choices=("default", "reduce-overhead", "max-autotune",
                                 "max-autotune-no-cudagraphs"),
                        default="default")
    parser.add_argument("--torch-profiler", action="store_true",
                        help="Capture a bounded PyTorch operator trace for each run; adds overhead.")
    parser.add_argument("--torch-profiler-top-ops", type=int, default=40,
                        help="Number of top PyTorch operators included in the detailed report.")
    parser.add_argument("--torch-profiler-with-stack", action="store_true",
                        help="Capture source stacks for operator attribution; requires --torch-profiler.")
    parser.add_argument("--trace-memory", action="store_true",
                        help="Enable expensive Python allocation tracing (tracemalloc).")
    args = parser.parse_args()

    # Set before policy import/construction and before profiler instrumentation.
    os.environ["TFT_GRU_COMPILE"] = "0" if args.no_compile_gru else "1"
    os.environ["TFT_GRU_COMPILE_MODE"] = args.gru_compile_mode
    os.environ["TFT_GRU_SEQUENCE_COMPILE"] = "1" if args.sequence_compile else "0"
    os.environ["TFT_GRU_SEQUENCE_COMPILE_MODE"] = args.sequence_compile_mode

    if not 0 <= args.seed <= 0xFFFFFFFF or args.seed + args.repeats - 1 > 0xFFFFFFFF:
        parser.error("--seed and repeat-derived seeds must fit uint32")
    if args.repeats <= 0:
        parser.error("--repeats must be > 0")
    if min(args.updates, args.rollout_steps, args.batch_size, args.ppo_epochs) <= 0:
        parser.error("updates, rollout-steps, batch-size and ppo-epochs must be > 0")
    if not args.lobbies or any(value <= 0 for value in args.lobbies):
        parser.error("--lobbies must contain positive values")
    if args.torch_profiler_top_ops <= 0:
        parser.error("--torch-profiler-top-ops must be > 0")
    if args.torch_profiler_with_stack and not args.torch_profiler:
        parser.error("--torch-profiler-with-stack requires --torch-profiler")

    output_dir = args.output_dir.expanduser().resolve()
    if output_dir.exists() and any(output_dir.iterdir()):
        parser.error(f"output directory is not empty: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = (args.report or output_dir / "phase-a-profile.json").expanduser().resolve()

    profiler = Profiler()
    if args.trace_memory:
        tracemalloc.start()
    memory_before = process_memory()
    cpu_before = time.process_time()
    wall_start = time.perf_counter()
    reports = []

    torch_profiler_holder = {'active': None}
    torch = install_instrumentation(profiler, torch_profiler_holder)
    from trainer import Trainer
    from training_config import TrainingConfig

    seeds = [args.seed + repeat_index for repeat_index in range(args.repeats)]
    expected_runs = args.repeats * len(args.lobbies)
    for repeat_index, run_seed in enumerate(seeds):
        for lobby_index, lobby_count in enumerate(args.lobbies):
            run_number = repeat_index * len(args.lobbies) + lobby_index + 1
            print(
                f"PROFILE START: {run_number}/{expected_runs} "
                f"repeat={repeat_index + 1}/{args.repeats} "
                f"seed={run_seed} lobbies={lobby_count} "
                f"updates={args.updates} rollout={args.rollout_steps}",
                flush=True,
            )
            profiler.reset_run()
            run_dir = output_dir / f"repeat-{repeat_index}-seed-{run_seed}" / f"lobbies-{lobby_count}"
            run_dir.mkdir(parents=True, exist_ok=True)
            os.environ.update({
                "TFT_TRAIN_SEED": str(run_seed),
                "TFT_NUM_LOBBIES": str(lobby_count),
                "TFT_TOTAL_UPDATES": str(args.updates),
                "TFT_ROLLOUT_STEPS": str(args.rollout_steps),
                "TFT_PPO_BATCH_SIZE": str(args.batch_size),
                "TFT_PPO_EPOCHS": str(args.ppo_epochs),
                "TFT_PPO_LR": "0.0003",
                "TFT_PPO_MIN_LR": "0.00005",
                "TFT_PPO_LR_SCHEDULE_UPDATES": "1000",
                "TFT_PPO_ADAM_EPS": "0.00001",
                "TFT_PPO_ADAM_BETA1": "0.9",
                "TFT_PPO_ADAM_BETA2": "0.999",
                "TFT_PPO_WEIGHT_DECAY": "0.0",
                "TFT_PPO_CLIP_COEF": "0.2",
                "TFT_PPO_ENT_COEF": "0.02",
                "TFT_PPO_ENT_COEF_FINAL": "0.005",
                "TFT_PPO_ENT_DECAY_RATE": "2.0",
                "TFT_PPO_ENT_SCHEDULE_UPDATES": "1000",
                "TFT_PPO_VF_COEF": "0.5",
                "TFT_PPO_MAX_GRAD_NORM": "0.5",
                "TFT_PPO_TARGET_KL": "0.02",
                "TFT_PPO_GAMMA": "0.99",
                "TFT_PPO_GAE_LAMBDA": "0.95",
                "TFT_PPO_DEVICE": args.device,
                "TFT_GRU_COMPILE": "0" if args.no_compile_gru else "1",
                "TFT_GRU_COMPILE_MODE": args.gru_compile_mode,
                "TFT_GRU_SEQUENCE_COMPILE": "1" if args.sequence_compile else "0",
                "TFT_GRU_SEQUENCE_COMPILE_MODE": args.sequence_compile_mode,
                "TFT_LOBBY_WORKERS": "0",
                "TFT_CHECKPOINT_PATH": str(run_dir / "native_ppo_checkpoint.pt"),
                "TFT_RUN_MANIFEST_PATH": str(run_dir / "run_manifest.json"),
                "TFT_OPGG_DISABLE_REFRESH": "1",
                "TFT_COMPOSITION_INTELLIGENCE_ENABLED": "1",
            })

            benchmark_values = {
                "learning_rate": 3e-4,
                "min_learning_rate": 5e-5,
                "lr_schedule_updates": 1000,
                "adam_eps": 1e-5,
                "adam_beta1": 0.9,
                "adam_beta2": 0.999,
                "weight_decay": 0.0,
                "clip_coef": 0.2,
                "entropy_coef_initial": 0.02,
                "entropy_coef_final": 0.005,
                "entropy_decay_rate": 2.0,
                "entropy_schedule_updates": 1000,
                "vf_coef": 0.5,
                "max_grad_norm": 0.5,
                "target_kl": 0.02,
                "batch_size": args.batch_size,
                "ppo_epochs": args.ppo_epochs,
                "rollout_steps": args.rollout_steps,
                "num_lobbies": lobby_count,
                "device": args.device,
                "total_updates": args.updates,
                "gamma": 0.99,
                "gae_lambda": 0.95,
                "seed": run_seed,
                "lobby_workers": 0,
            }
            training_config = TrainingConfig()
            for name, value in benchmark_values.items():
                if hasattr(training_config, name):
                    setattr(training_config, name, value)
            training_config.validate()
            init_start = time.perf_counter()
            trainer = Trainer(num_envs=lobby_count, config=training_config)
            init_ms = (time.perf_counter() - init_start) * 1000.0
            effective_config = trainer.config.to_dict()
            for path_key in ("checkpoint_path", "log_dir", "run_manifest_path"):
                effective_config.pop(path_key, None)
            effective_config.pop("lobby_workers", None)
            effective_config.pop("device", None)
            # Instrument the exact optimizer instance owned by PPO. Older baseline
            # revisions expose it only through PPO; current revisions share it on Trainer.
            ppo_optimizer = getattr(getattr(trainer, "ppo", None), "optimizer", None)
            trainer_optimizer = getattr(trainer, "optimizer", None)
            active_optimizer = ppo_optimizer or trainer_optimizer
            if active_optimizer is not None:
                original_optimizer_zero_grad = active_optimizer.zero_grad

                def timed_optimizer_zero_grad(*zero_args, **zero_kwargs):
                    return profiler.measure(
                        "optimizer.zero_grad", original_optimizer_zero_grad,
                        *zero_args, **zero_kwargs
                    )

                active_optimizer.zero_grad = timed_optimizer_zero_grad

                # Use optimizer hooks instead of replacing optimizer.step().
                # Replacing step after scheduler construction triggers PyTorch's
                # scheduler-order warning and can interfere with optimizer wrappers.
                if hasattr(active_optimizer, "register_step_pre_hook") and hasattr(active_optimizer, "register_step_post_hook"):
                    optimizer_step_started = []

                    def optimizer_step_pre_hook(optimizer, step_args, step_kwargs):
                        optimizer_step_started.append(time.perf_counter())

                    def optimizer_step_post_hook(optimizer, step_args, step_kwargs):
                        if optimizer_step_started:
                            elapsed = (time.perf_counter() - optimizer_step_started.pop()) * 1000.0
                            profiler.samples["optimizer.step"].append(elapsed)
                            profiler.calls["optimizer.step"] += 1

                    active_optimizer.register_step_pre_hook(optimizer_step_pre_hook)
                    active_optimizer.register_step_post_hook(optimizer_step_post_hook)

            initial_policy_state_sha256 = state_dict_sha256(trainer.policy.state_dict())
            batch_manager = getattr(trainer.vec_env, "_batch_manager", None)
            worker_count = getattr(batch_manager, "worker_count", None)
            memory_before_run = process_memory()
            cpu_before_run = time.process_time()
            traced_current_before = 0
            if args.trace_memory:
                traced_current_before, _ = tracemalloc.get_traced_memory()
                tracemalloc.reset_peak()
            try:
                if trainer.device.type == "cuda":
                    torch.cuda.synchronize(trainer.device)
                train_start = time.perf_counter()
                torch_profile_summary = None
                if args.torch_profiler:
                    activities = [torch.profiler.ProfilerActivity.CPU]
                    if trainer.device.type == "cuda":
                        activities.append(torch.profiler.ProfilerActivity.CUDA)
                    warmup_updates = 1 if args.updates > 1 else 0
                    active_updates = 1
                    profiler_kwargs = {
                        "activities": activities,
                        "schedule": torch.profiler.schedule(
                            wait=0, warmup=warmup_updates, active=active_updates, repeat=1
                        ),
                        # Shape and allocator tracking greatly inflate traces and
                        # can make export dominate the actual training run.
                        "record_shapes": False,
                        "profile_memory": False,
                        "with_stack": args.torch_profiler_with_stack,
                    }
                    stack_capture_mode = "disabled"
                    if args.torch_profiler_with_stack:
                        experimental_config_type = getattr(
                            getattr(torch, "_C", None), "_profiler", None
                        )
                        experimental_config_type = getattr(
                            experimental_config_type, "_ExperimentalConfig", None
                        )
                        if experimental_config_type is not None:
                            profiler_kwargs["experimental_config"] = (
                                experimental_config_type(verbose=True)
                            )
                            stack_capture_mode = "verbose"
                        else:
                            stack_capture_mode = "with_stack_only_unsupported_verbose_config"
                    with torch.profiler.profile(**profiler_kwargs) as torch_profile:
                        torch_profiler_holder["active"] = torch_profile
                        try:
                            trainer.train(total_updates=args.updates, rollout_steps=args.rollout_steps)
                        finally:
                            torch_profiler_holder["active"] = None
                    trace_path = run_dir / "torch-profiler.trace.json"
                    operator_path = run_dir / "torch-profiler-operators.json"
                    table_path = run_dir / "torch-profiler-operators.txt"
                    averages = torch_profile.key_averages()
                    operator_rows = []
                    for event in sorted(
                        averages,
                        key=lambda item: float(getattr(item, "self_cpu_time_total", 0.0)),
                        reverse=True,
                    )[:args.torch_profiler_top_ops]:
                        operator_rows.append({
                            "operator": str(getattr(event, "key", "unknown")),
                            "calls": int(getattr(event, "count", 0)),
                            "self_cpu_time_us": round(float(getattr(event, "self_cpu_time_total", 0.0)), 3),
                            "total_cpu_time_us": round(float(getattr(event, "cpu_time_total", 0.0)), 3),
                            "self_device_time_us": round(float(getattr(
                                event, "self_device_time_total",
                                getattr(event, "self_cuda_time_total", 0.0)
                            )), 3),
                            "self_cpu_memory_bytes": int(getattr(event, "self_cpu_memory_usage", 0)),
                            "self_device_memory_bytes": int(getattr(
                                event, "self_device_memory_usage",
                                getattr(event, "self_cuda_memory_usage", 0)
                            )),
                        })
                    export_errors = []
                    try:
                        torch_profile.export_chrome_trace(str(trace_path))
                    except Exception as exc:
                        export_errors.append(f"chrome_trace: {type(exc).__name__}: {exc}")
                    try:
                        operator_path.write_text(
                            json.dumps(operator_rows, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8",
                        )
                    except Exception as exc:
                        export_errors.append(f"operators_json: {type(exc).__name__}: {exc}")
                    try:
                        table_path.write_text(
                            averages.table(
                                sort_by="self_cpu_time_total",
                                row_limit=args.torch_profiler_top_ops,
                            ),
                            encoding="utf-8",
                        )
                    except Exception as exc:
                        export_errors.append(f"operators_table: {type(exc).__name__}: {exc}")
                    grouped_stack_events = (
                        torch_profile.key_averages(group_by_stack_n=12)
                        if args.torch_profiler_with_stack else []
                    )
                    top_operator_stacks = summarize_profiler_stacks(
                        grouped_stack_events,
                        {row["operator"] for row in operator_rows},
                        # Retain stack rows for every selected top operator. The old
                        # default of 10 silently omitted lower-ranked groups such as
                        # aten::copy_ even when PyTorch had captured their stacks.
                        limit=max(10, args.torch_profiler_top_ops),
                    ) if args.torch_profiler_with_stack else []
                    # Keep copy attribution independent from the global top-N
                    # ranking. High-frequency copy_ events can be omitted from the
                    # global stack list even when their aggregate operator row is
                    # prominent (as happened in the eager PPO profile).
                    copy_operator_stacks = summarize_profiler_stacks(
                        grouped_stack_events,
                        {"aten::copy_"},
                        limit=50,
                    ) if args.torch_profiler_with_stack else []
                    stack_events_with_stack = sum(
                        1 for event in grouped_stack_events
                        if getattr(event, "stack", None)
                    )
                    torch_profile_summary = {
                        "trace": str(trace_path) if trace_path.exists() else None,
                        "operators_json": str(operator_path) if operator_path.exists() else None,
                        "operators_table": str(table_path) if table_path.exists() else None,
                        "warmup_updates": warmup_updates,
                        "active_updates": active_updates,
                        "top_operators": operator_rows,
                        "top_operator_stacks": top_operator_stacks,
                        "copy_operator_stacks": copy_operator_stacks,
                        "with_stack": bool(args.torch_profiler_with_stack),
                        "stack_capture_mode": stack_capture_mode,
                        "stack_grouped_event_count": len(grouped_stack_events),
                        "stack_grouped_events_with_stack": stack_events_with_stack,
                        "stack_attribution_status": (
                            "available" if top_operator_stacks else
                            "no_stacks_recorded" if args.torch_profiler_with_stack else
                            "disabled"
                        ),
                        "export_errors": export_errors,
                    }
                    if export_errors:
                        print("WARNING: PyTorch profiler export was incomplete: " + "; ".join(export_errors),
                              file=sys.stderr, flush=True)
                else:
                    trainer.train(total_updates=args.updates, rollout_steps=args.rollout_steps)
                if trainer.device.type == "cuda":
                    torch.cuda.synchronize(trainer.device)
                train_ms = (time.perf_counter() - train_start) * 1000.0
                cpu_ms_run = (time.process_time() - cpu_before_run) * 1000.0
                memory_after_run = process_memory()
                traced_current_after = 0
                traced_peak_run = 0
                python_live_blocks = None
                if args.trace_memory:
                    traced_current_after, traced_peak_run = tracemalloc.get_traced_memory()
                    live_snapshot = tracemalloc.take_snapshot()
                    python_live_blocks = sum(
                        stat.count for stat in live_snapshot.statistics("filename")
                    )
                final_policy_state_sha256 = state_dict_sha256(trainer.policy.state_dict())
                rollout_buffer = profiler.rollout_buffer
                if rollout_buffer is None:
                    raise RuntimeError("Profiler did not observe a RolloutBuffer transition.")
                for name, attribute in (
                    ("obs", "obs"),
                    ("actions", "actions"),
                    ("logprobs", "logprobs"),
                    ("rewards", "rewards"),
                    ("dones", "dones"),
                    ("values", "values"),
                    ("semantic.numeric", "semantic_numeric"),
                    ("semantic.champion_ids", "semantic_champion_ids"),
                    ("semantic.trait_ids", "semantic_trait_ids"),
                    ("advantages", "advantages"),
                    ("returns", "returns"),
                    ("trajectory_valid", "trajectory_valid"),
                    ("optimization_valid", "optimization_valid"),
                ):
                    value = getattr(rollout_buffer, attribute, None)
                    if value is not None:
                        profiler.digest_value(name, value)
                for mask_name, mask_value in sorted(
                    getattr(rollout_buffer, "masks", {}).items(),
                    key=lambda item: str(item[0]),
                ):
                    profiler.digest_text("masks", str(mask_name))
                    profiler.digest_value("masks", mask_value)
                for name, row in profiler.native_hash_rows:
                    profiler.digest_text("native." + name, row)
            finally:
                trainer.vec_env.close()
            step_count = args.updates * args.rollout_steps
            decision_count = lobby_count * 8 * step_count
            native_heap_before = memory_before_run.get("native_heap_used_bytes")
            native_heap_after = memory_after_run.get("native_heap_used_bytes")
            recurrent_profile = profiler.recurrent_report()
            recurrent_profile["implementation"] = (
                "eager" if args.no_compile_gru else "torch.compile"
            )
            if not args.no_compile_gru:
                recurrent_profile["note"] = (
                    "GRUCell runs through torch.compile. Per-node tensor-hook timing is "
                    "disabled to avoid graph breaks and measurement distortion; compare "
                    "inclusive policy.evaluate_actions and ppo.update timings."
                )

            sequence_compile_profile = recurrent_sequence_compile_report(trainer.policy)
            reports.append({
                "repeat": repeat_index,
                "seed": run_seed,
                "lobbies": lobby_count,
                "players": lobby_count * 8,
                "worker_count": int(worker_count) if worker_count is not None else None,
                "effective_config": effective_config,
                "lobby_execution": (
                    "native-worker-pool" if worker_count is not None and worker_count > 1
                    else "native-sequential"
                ),
                "initial_policy_state_sha256": initial_policy_state_sha256,
                "final_policy_state_sha256": final_policy_state_sha256,
                "functional_rows": int(profiler.functional_rows),
                "functional_trace": profiler.functional_report(),
                "decisions": decision_count,
                "initialization_ms": round(init_ms, 3),
                "training_wall_ms": round(train_ms, 3),
                "mean_step_ms": round(train_ms / step_count, 3),
                "player_decisions_per_second": round(
                    decision_count / max(train_ms / 1000.0, 1e-9), 3
                ),
                "process_cpu_ms": round(cpu_ms_run, 3),
                "rss_before_bytes": memory_before_run.get("rss_bytes"),
                "rss_after_bytes": memory_after_run.get("rss_bytes"),
                "rss_delta_bytes": (
                    memory_after_run["rss_bytes"] - memory_before_run["rss_bytes"]
                    if memory_after_run.get("rss_bytes") is not None
                    and memory_before_run.get("rss_bytes") is not None else None
                ),
                "native_heap_used_before_bytes": native_heap_before,
                "native_heap_used_after_bytes": native_heap_after,
                "native_heap_used_delta_bytes": (
                    native_heap_after - native_heap_before
                    if native_heap_after is not None and native_heap_before is not None else None
                ),
                "python_tracemalloc_enabled": bool(args.trace_memory),
                "python_tracemalloc_current_delta_bytes": (
                    int(traced_current_after - traced_current_before) if args.trace_memory else None
                ),
                "python_tracemalloc_peak_bytes": int(traced_peak_run) if args.trace_memory else None,
                "python_live_traced_blocks": int(python_live_blocks) if python_live_blocks is not None else None,
                "rollout_tensor_bytes_copied": profiler.counters.get(
                    "rollout.tensor_bytes_copied", 0
                ),
                "native_transport_buffer_count": profiler.counters.get(
                    "native.transport_buffer_count", 0
                ),
                "native_transport_buffer_bytes": profiler.counters.get(
                    "native.transport_buffer_bytes", 0
                ),
                "native_strategic_profile_metrics": {
                    "available": True,
                    "enabled": True,
                    "totals": {
                        key: int(profiler.counters.get("native.strategic_profile." + key, 0))
                        for key in (
                            "calls", "total_nanoseconds", "before_calls", "before_nanoseconds",
                            "after_calls", "after_nanoseconds", "candidate_evaluations",
                            "trait_recalculations",
                        )
                    },
                    "per_lobby": [
                        {
                            "lobby_index": lobby_index,
                            **{
                                key: int(profiler.counters.get(
                                    f"native.strategic_profile.lobby_{lobby_index}.{key}", 0
                                ))
                                for key in (
                                    "calls", "total_nanoseconds", "before_calls", "before_nanoseconds",
                                    "after_calls", "after_nanoseconds", "candidate_evaluations",
                                    "trait_recalculations",
                                )
                            },
                        }
                        for lobby_index in range(lobby_count)
                    ],
                },
                "run_dir": str(run_dir),
                "device": str(trainer.device),
                "gru_compile_enabled": bool(trainer.policy.recurrent_compile_enabled),
                "gru_compile_mode": args.gru_compile_mode if not args.no_compile_gru else None,
                "recurrent_sequence_compile": sequence_compile_profile,
                "timings": profiler.report(),
                "composition_candidate_mask_profile": (
                    profiler.composition_candidate_mask_report()
                ),
                "composition_candidate_flow_profile": (
                    profiler.composition_candidate_flow_report()
                ),
                "torch_profiler": torch_profile_summary,
                "recurrent_profile": recurrent_profile,
                "counters": profiler.counter_report(),
            })

            # Persist completed runs immediately. If a later lobby crashes or the
            # user interrupts the process, completed measurements remain usable.
            progress_path = output_dir / "profile.progress.json"
            progress_payload = {
                "schema_version": 1,
                "status": "running",
                "completed_runs": len(reports),
                "expected_runs": args.repeats * len(args.lobbies),
                "configuration": {
                    "seed": args.seed,
                    "seeds": seeds,
                    "repeats": args.repeats,
                    "updates": args.updates,
                    "lobby_counts": args.lobbies,
                    "rollout_steps": args.rollout_steps,
                    "batch_size": args.batch_size,
                    "ppo_epochs": args.ppo_epochs,
                    "device": args.device,
                    "torch_profiler_enabled": bool(args.torch_profiler),
                },
                "runs": reports,
            }
            progress_path.write_text(
                json.dumps(progress_payload, indent=2, ensure_ascii=False) + "\n",
                encoding="utf-8",
            )
            print(
                f"PROFILE PROGRESS: {len(reports)}/{args.repeats * len(args.lobbies)} runs saved -> {progress_path}",
                flush=True,
            )

    wall_ms = (time.perf_counter() - wall_start) * 1000.0
    cpu_ms = (time.process_time() - cpu_before) * 1000.0
    current = peak = 0
    if args.trace_memory:
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
    memory_after = process_memory()

    report = {
        "schema_version": 2,
        "benchmark": "tft.native-ppo-cutover.full-training-profile",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "revision": git_revision(),
        "system": {
            "platform": platform.platform(),
            "python": sys.version,
            "processor": platform.processor(),
            "logical_cpu_count": os.cpu_count(),
            "runner_os": os.environ.get("RUNNER_OS"),
            "runner_arch": os.environ.get("RUNNER_ARCH"),
            "runner_image_os": os.environ.get("ImageOS"),
            "runner_image_version": os.environ.get("ImageVersion"),
            "torch": __import__("torch").__version__,
            "torch_cuda_version": __import__("torch").version.cuda,
            "cuda_available": bool(__import__("torch").cuda.is_available()),
            "cuda_device_name": (
                __import__("torch").cuda.get_device_name(0)
                if __import__("torch").cuda.is_available() else None
            ),
            "numpy": __import__("numpy").__version__,
        },
        "configuration": {
            "seed": args.seed,
            "seeds": seeds,
            "repeats": args.repeats,
            "updates": args.updates,
            "lobby_counts": args.lobbies,
            "players_per_lobby": 8,
            "rollout_steps": args.rollout_steps,
            "batch_size": args.batch_size,
            "ppo_epochs": args.ppo_epochs,
            "device": args.device,
            "gru_compile_enabled": not bool(args.no_compile_gru),
            "gru_compile_mode": args.gru_compile_mode if not args.no_compile_gru else None,
            "recurrent_sequence_compile_enabled": bool(args.sequence_compile),
            "recurrent_sequence_compile_mode": args.sequence_compile_mode if args.sequence_compile else None,
            "ppo_enabled": True,
            "semantic_batch_enabled": True,
            "profiling_feature_flag": "NativeCallProxy enables aggregated and per-lobby strategic profile metrics for benchmark runs only",
            "torch_profiler_enabled": bool(args.torch_profiler),
            "python_tracemalloc_enabled": bool(args.trace_memory),
            "torch_profiler_top_ops": args.torch_profiler_top_ops if args.torch_profiler else None,
            "torch_profiler_with_stack": bool(args.torch_profiler_with_stack),
            "lobby_execution": "recorded-per-run",
        },
        "build": {
            "build_type": "Release",
            "cmake": command_version(["cmake", "--version"]),
            "cxx_compiler": command_version(["c++", "--version"]),
        },
        "runs": reports,
        "process": {
            "wall_ms": round(wall_ms, 3),
            "cpu_ms": round(cpu_ms, 3),
            "python_tracemalloc_enabled": bool(args.trace_memory),
            "python_tracemalloc_current_bytes": int(current) if args.trace_memory else None,
            "python_tracemalloc_peak_bytes": int(peak) if args.trace_memory else None,
            "memory_before": memory_before,
            "memory_after": memory_after,
        },
        "limitations": [
            "native.strategic_profile.capture/before/after are native Engine timings enabled per engine only by the benchmark's NativeCallProxy; candidate_evaluations and trait_recalculations are native counters",
            "rollout.recurrent_batches includes lazy generator consumption by PPO; interpret it alongside ppo.update_total and do not sum inclusive timings",
            "policy.encode, policy.gru_cell, policy.gru_cell_backward, policy.candidate_features, policy.item_state_features and policy.critic_value isolate major policy sub-stages; parent timings are inclusive and must not be summed",
            "eager runs instrument each GRUCell forward/backward node; compiled runs disable those hooks to avoid graph breaks and use inclusive policy/PPO timings",
            "GRUCell compilation is controlled independently by --no-compile-gru/TFT_GRU_COMPILE; recurrent sequence replay compilation is opt-in via --sequence-compile/TFT_GRU_SEQUENCE_COMPILE and each run records requested, initialized, failed and effective path state",
            "sequence-compile reports compiled only when the compiled callable was initialized and no fallback was recorded; requested_not_exercised means the replay path was not reached during the measured training run",
            "torch.compile includes lazy compilation cost on first invocation; compare cold-start cost separately from warmed steady-state updates",
            "audit.temporal_attribution and audit.action_efficiency isolate Python audit consumers; native carrier extraction inside binding calls remains included in binding timings",
            "wrapper.step is inclusive and contains binding calls; do not sum inclusive timing rows",
            "native_heap_used_bytes is a glibc mallinfo2 live-heap sample, not a count of every Engine allocation",
            "native_transport_buffer_count/bytes cover native PPO carrier arrays; item/anvil views share their numeric owner",
            "rollout_tensor_bytes_copied counts explicit tensor payloads copied into RolloutBuffer storage",
            "tracemalloc excludes native C++ allocations and some allocator-owned memory",
            "RSS is process-wide and sampled before/after; use an external sampler for peak RSS over time",
            "profiling hooks add overhead; compare revisions using the same script and configuration",
            "each repeat/lobby-count run uses a separate fresh checkpoint/log directory",
            "functional trace hashes actions, rewards, dones, observations, masks, semantic arrays and native decision hashes when exposed",
            "three repeat-derived seeds are compared identically across all revisions",
            "optional torch.profiler traces are bounded to warm-up plus one active PPO update per run; shape and memory recording are disabled to limit export overhead",
            "Chrome traces and operator summaries are local profiling artifacts and should not be committed",
        ],
    }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                           encoding="utf-8")

    # Keep progress as "running" during collection; finalize it only after the
    # complete report has been persisted successfully.
    progress_path = output_dir / "profile.progress.json"
    if progress_path.exists():
        progress_payload = json.loads(progress_path.read_text(encoding="utf-8"))
        completed_runs = int(progress_payload.get("completed_runs", 0))
        expected_runs = int(progress_payload.get("expected_runs", 0))
        progress_payload["status"] = (
            "completed" if completed_runs == expected_runs else "incomplete"
        )
        progress_payload["completed_at_utc"] = datetime.now(timezone.utc).isoformat()
        progress_path.write_text(
            json.dumps(progress_payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    print(json.dumps({
        "report": str(report_path),
        "revision": report["revision"],
        "wall_ms": report["process"]["wall_ms"],
        "tracemalloc_peak_bytes": report["process"]["python_tracemalloc_peak_bytes"],
        "timing_keys_by_lobby_count": {
            str(run["lobbies"]): sorted(run["timings"])
            for run in reports
        },
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
