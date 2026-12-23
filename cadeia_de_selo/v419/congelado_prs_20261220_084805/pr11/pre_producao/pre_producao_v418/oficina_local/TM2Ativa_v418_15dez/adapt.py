# Derivative of the local ODecisorExaustivo. Implement a polarity pass and sparse increment.
from pathlib import Path
import re,sys
here=Path(__file__).resolve().parent
source=(here/'ODecisorExaustivo.lean').read_text(encoding='utf8')
def part(a,b):return '\n'.join(source.splitlines()[a-1:b])+'\n'
s="""import Cells
/- Local adaptation of TGLExt.ODecisorExaustivo.lean.
   The extra control scans literal signs in reverse, then the counter
   only pays carries for free positions. The input and output are unchanged. -/
set_option autoImplicit false
set_option maxHeartbeats 5000000
namespace Active418
open TGLExt.APonteAoTM2 TGLExt.AFronteiraNaLinguaClassica

open Slot
"""+part(33,87).replace('.esq => Bool','.esq => Slot').replace('.dir => Bool','.dir => Slot').replace('ini | rst','ini | survey | back | rst').replace('Option Bool','Option Slot')
s+="""
def bate (x : Option Slot) (b : Bool) := x.map value == some b

def canFlip : Option Slot → Bool
  | some lo => true
  | _ => false

open Turing.TM2.Stmt in
"""+part(101,108).replace('(fun _ => false)','(fun _ => Slot.blank)').replace('DΛ.rst','DΛ.survey')
s+="""
  | .survey =>
    pop DK.rev (fun s x => {s with sym := x})
      (branch (fun s => s.sym.isSome)
        (push DK.ent (fun s => s.sym.getD Simbolo.tick)
          (branch (fun s => ehTick s.sym)
            (pop DK.dir (fun s x => {s with bit := x})
              (branch (fun s => s.bit.isSome)
                (push DK.esq (fun s => s.bit.getD blank) (goto fun _ => DΛ.survey))
                (goto fun _ => DΛ.survey)))
            (branch (fun s => ehLitT s.sym || ehLitF s.sym)
              (pop DK.dir (fun s x => {s with bit := x})
                (branch (fun s => s.bit.isSome)
                  (push DK.dir (fun s => mark (s.bit.getD blank) (ehLitT s.sym))
                    (load (fun _ => dInit) (goto fun _ => DΛ.back)))
                  (load (fun _ => dInit) (goto fun _ => DΛ.back))))
              (load (fun _ => dInit) (goto fun _ => DΛ.survey)))))
        (load (fun _ => dInit) (goto fun _ => DΛ.lit)))
  | .back =>
    pop DK.esq (fun s x => {s with bit := x})
      (branch (fun s => s.bit.isSome)
        (push DK.dir (fun s => s.bit.getD blank) (goto fun _ => DΛ.back))
        (goto fun _ => DΛ.survey))
"""
s+=part(109,156).replace('s.bit.getD false','s.bit.getD blank')
s+="""
  | .inc =>
    pop DK.dir (fun s x => {s with bit := x})
      (branch (fun s => canFlip s.bit)
        (push DK.dir (fun _ => hi) (goto fun _ => DΛ.vol2))
        (branch (fun s => s.bit.isSome)
          (push DK.esq (fun s => reset (s.bit.getD blank)) (goto fun _ => DΛ.inc))
          (goto fun _ => DΛ.lim1)))
"""
s+=part(166,210).replace('s.bit.getD false','s.bit.getD blank')
def slots(s):
 return s.replace('List Bool','List Slot').replace('Option Bool','Option Slot')
s+=slots(part(211,311)).replace('(s : List Slot)','(s : List Bool)')
s+="""
theorem verifica_eq (F : Raw) (bs : List Slot) :
    verificaNaFita F (bs.map value) = F.all (fun C => C.any (fun p => bate bs[p.1]? p.2)) := by
  simp [verificaNaFita,bate,List.getElem?_map]
"""
s+=slots(part(329,345)).replace('.rst','.survey').replace('length false','length blank').replace('false :: d','blank :: d')
s+=slots(part(346,578)).replace('verificaNaFita F d','verificaNaFita F (d.map value)')
s+=slots(part(613,700))+part(958,965)
s=re.sub(r'/--.*?-/|/-!.*?-/','',s,flags=re.S)
s+='\nend Active418\n'
# Print every theorem, including the nested Runs namespace.
ns=[]
for line in s.splitlines():
 if line.startswith('namespace '):ns.append(line.split()[1])
 if line.startswith('end '):ns.pop()
 if line.startswith('theorem '):s+='#print axioms '+'.'.join(ns+[line.split()[1]])+'\n'
print(s,end='')
