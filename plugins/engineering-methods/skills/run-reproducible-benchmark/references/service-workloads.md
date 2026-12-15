# Complete service workloads

Declare arrival pattern, concurrency, queue/admission bounds, useful output,
deadline, overload policy, duration, and drain boundary. Record queue wait and
execution separately, with errors, drops, late work, and output validity. A
capacity claim needs sustained behavior under the declared SLO and thermal
conditions, including relevant coexisting work and instrumentation overhead.

## Packet parsers and streams

Pin capture/service-map/schema identity, protocol/context mix, key distribution,
state cardinality, worker configuration, and output density. Check conservation
from input through parser outcomes, state/events, shedding, and written output.
Avoid hidden copies or artificial key homogeneity in the harness. Preserve the
scalar/reference semantic path and malformed/truncated/limit behavior.
CPU quota shaping is a pressure profile, not simulated performance of another
machine. Cached replay and live capture remain separate evidence classes.

## LLM inference

Pin model, tokenizer, chat template, quantization, runtime/patches, prompt/scorer,
context, decoding/seed, batch, cache, offload, and stop policy. Establish token,
logit/top-k, cache/reset, cancellation, and lifecycle correctness as appropriate
before timing. Report prompt processing and decode separately, with cold/warm
startup, TTFT, complete-request tails, memory, quality, and accepted useful
tokens. Speculative proposals are not accepted-token throughput.

## Audio codecs

Pin codec/release/mode, bitstream contract, weights, sample rate, corpus, channel
layout, and quality oracle. Separate exact bitstream checks from toleranced
audio quality. Benchmark encode, decode, and duplex separately. Preserve native
sample-rate tracks; include resampling and packetization in a system track's
cost. Track valid/late/dropped frames and reset/impairment behavior. Do not
infer stream capacity from FLOPs, parameter count, or one favorable leaf.
