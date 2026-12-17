import Rows000
import Rows006
import Rows012
import Rows018
import Rows024
import Rows030
import Rows036
import Rows042
import Rows048
import Rows054
import Rows060
import Rows066
import Rows072
import Rows078
import Rows084
import Rows090
import Rows096
import Rows102
import Rows108
import Rows114
import Rows120
import Rows126
import Rows132
import Rows138
import Rows144
import Rows150
import Rows156
import Rows162
import Rows168
import Rows174
import Rows180
import Rows186
import Rows192
import Rows198
namespace Signed.Profiles
theorem allRows : Rows 0 202 := chain 0 6 202 section0 (chain 6 12 202 section6 (chain 12 18 202 section12 (chain 18 24 202 section18 (chain 24 30 202 section24 (chain 30 36 202 section30 (chain 36 42 202 section36 (chain 42 48 202 section42 (chain 48 54 202 section48 (chain 54 60 202 section54 (chain 60 66 202 section60 (chain 66 72 202 section66 (chain 72 78 202 section72 (chain 78 84 202 section78 (chain 84 90 202 section84 (chain 90 96 202 section90 (chain 96 102 202 section96 (chain 102 108 202 section102 (chain 108 114 202 section108 (chain 114 120 202 section114 (chain 120 126 202 section120 (chain 126 132 202 section126 (chain 132 138 202 section132 (chain 138 144 202 section138 (chain 144 150 202 section144 (chain 150 156 202 section150 (chain 156 162 202 section156 (chain 162 168 202 section162 (chain 168 174 202 section168 (chain 174 180 202 section174 (chain 180 186 202 section180 (chain 186 192 202 section186 (chain 192 198 202 section192 (chain 198 202 202 section198 (endRows 202))))))))))))))))))))))))))))))))))
theorem knots (i k : Nat) (hi : i < 202) (hk : k < 3002) : covers i k :=
  entryBound (allRows i (Nat.zero_le _) hi) hk
#print axioms knots
end Signed.Profiles
