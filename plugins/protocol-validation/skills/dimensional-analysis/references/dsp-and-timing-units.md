# DSP, framing and timing units

For each changed quantity identify unit, representation scale, range and origin. Examples: packed bytes versus complex samples/channel, 32-bit words versus octets, sample rate in Hz versus angular phase step, seconds versus tick counts, relative time versus absolute epoch, signed Q-format integer versus physical amplitude.

Addition/subtraction requires compatible units and normalization; multiplication/division changes dimensions. Counts and dimensionless ratios can still refer to different populations or conventions. dB amplitude uses a different linear relationship from dB power. Preserve the documented convention and conversion direction.

Check integer intermediates, conversion ordering, signed extension, saturation/wrap, rounding and accumulation growth. A mathematically correct formula can overflow before division. Independent vectors should include a useful known value and relevant boundaries. Valid zero/empty cases, documented sentinels and bounded input preconditions are part of the contract rather than automatic findings.

Document only the units needed to make the changed interface/expression clear. Unknown dimensions should drive source/reference lookup or an explicit limitation; do not infer them merely to complete an annotation campaign.
