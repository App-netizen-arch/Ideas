import Lake
open Lake DSL

package threecFormalization where
  version := v!"0.1.0"

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.37.1"

@[default_target]
lean_lib ThreeC
