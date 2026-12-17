import StartLift
import Inclusion
import CellCheck
import SameForms
import Lean.Replay

open Lean
set_option maxHeartbeats 0

/- No proof declarations enter the elaborator environment. Replay the modules in import
order using the kernel replay routine on which leanchecker is based. The checker
requires single-part modules and fails on split module files. -/
run_cmd do
  let out ← IO.getStdout
  out.putStrLn "imported parents"
  out.flush
  let names := (← IO.FS.readFile "modules").splitOn "\n" |>.flatMap
    (fun line => (line.splitOn " ").filter (· != ""))
  let mut kernel := (← getEnv).toKernelEnv
  for n in names do
    let path : System.FilePath := n ++ ".olean"
    if (← (OLeanLevel.server.adjustFileName path).pathExists) ||
       (← (OLeanLevel.private.adjustFileName path).pathExists) then
      throwError "multi-part module {n}"
    let parts ← readModuleDataParts #[path]
    unless parts.size = 1 do throwError "missing module {n}"
    let some (part,_) := parts[0]? | throwError "empty module {n}"
    unless part.constNames.size == part.constants.size do throwError "name count mismatch {n}"
    let mut decls : Std.HashMap Name ConstantInfo := {}
    for name in part.constNames, info in part.constants do
      unless name == info.name do throwError "declared name mismatch {name}"
      if info.isTheorem && name.getRoot == `Signed && (kernel.find? name).isSome then
        throwError "theorem already present {name}"
      decls := decls.insert name info
    unless decls.size > 0 do throwError "no declarations in {n}"
    kernel ← kernel.replay decls
    for name in part.constNames, info in part.constants do
      if info.isTheorem && !info.isUnsafe && !info.isPartial && (kernel.find? name).isNone then
        throwError "missing theorem after replay {name}"
    out.putStrLn s!"replayed {n} ({decls.size} declarations)"
    out.flush
  unless (kernel.find? `Signed.Lower.rateFromStep).isSome do throwError "rate theorem missing"
