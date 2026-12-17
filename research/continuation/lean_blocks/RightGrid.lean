import RightCost
namespace Signed.RightCost
set_option maxRecDepth 18000
set_option maxHeartbeats 80000000
theorem eq0 : panel 0 = (true,5711359255747485106528419753406309680) := by decide +kernel
theorem eq1 : panel 1 = (true,19448564989240971109055427576936451920) := by decide +kernel
theorem eq2 : panel 2 = (true,22335530696619079317506817265111645080) := by decide +kernel
theorem eq3 : panel 3 = (true,7993133753033392298323556173322879340) := by decide +kernel
theorem eq4 : panel 4 = (true,25232085067637928340926504359927077680) := by decide +kernel
theorem eq5 : panel 5 = (true,17763814386896836175066128206953351400) := by decide +kernel
theorem eq6 : panel 6 = (true,27858127799256862828177694182861584000) := by decide +kernel
theorem eq7 : panel 7 = (true,38841038856822821272770377948850762240) := by decide +kernel
theorem eq8 : panel 8 = (true,40063119208500998454947423671851377280) := by decide +kernel
theorem eq9 : panel 9 = (true,40576893669846632140213032524664140640) := by decide +kernel
theorem eq10 : panel 10 = (true,10121042297400277543487234257755390960) := by decide +kernel
theorem eq11 : panel 11 = (true,7804030389321648287276255254422923040) := by decide +kernel
theorem eq12 : panel 12 = (true,7292442650089646568071618645365324560) := by decide +kernel
theorem eq13 : panel 13 = (true,6794596264966909221343505088676682880) := by decide +kernel
theorem eq14 : panel 14 = (true,6310882467549812901427099271764962960) := by decide +kernel
theorem eq15 : panel 15 = (true,5841697362754978452326502976535399040) := by decide +kernel
theorem eq16 : panel 16 = (true,5387438893625514982104610826189048688) := by decide +kernel
theorem eq17 : panel 17 = (true,4948937122100261384587175854678625520) := by decide +kernel
theorem eq18 : panel 18 = (true,4526584385440116385124517343120836480) := by decide +kernel
theorem eq19 : panel 19 = (true,4120336302565110119198311391165958480) := by decide +kernel
theorem eq20 : panel 20 = (true,3730590635771409845745104899332129120) := by decide +kernel
theorem eq21 : panel 21 = (true,3357751913703245321012602401080031120) := by decide +kernel
theorem eq22 : panel 22 = (true,3002221677971254334814717793000460640) := by decide +kernel
theorem eq23 : panel 23 = (true,2664396263625820169770870538541328560) := by decide +kernel
theorem eq24 : panel 24 = (true,2344985074099302882681301384777682784) := by decide +kernel
theorem eq25 : panel 25 = (true,2044545438530830653745347991364508432) := by decide +kernel
theorem eq26 : panel 26 = (true,1763177221535191908330376086977519280) := by decide +kernel
theorem eq27 : panel 27 = (true,1501140477164488133403968019268554288) := by decide +kernel
theorem eq28 : panel 28 = (true,1258847301212651299296619038030969360) := by decide +kernel
theorem eq29 : panel 29 = (true,1036704493655892418008760856123193600) := by decide +kernel
theorem eq30 : panel 30 = (true,835074337482916449767526949673651472) := by decide +kernel
theorem eq31 : panel 31 = (true,654319869662192683118596888380891984) := by decide +kernel
theorem eq32 : panel 32 = (true,495027958503554743815671327698555056) := by decide +kernel
theorem eq33 : panel 33 = (true,357451947877631451832004434048238496) := by decide +kernel
theorem eq34 : panel 34 = (true,241693018074959889197822905900838736) := by decide +kernel
theorem eq35 : panel 35 = (true,148166774564243252250039938445182016) := by decide +kernel
theorem eq36 : panel 36 = (true,77290147541678912491340622753732336) := by decide +kernel
theorem eq37 : panel 37 = (true,29481391930958416590181945782591456) := by decide +kernel
theorem eq38 : panel 38 = (true,5157983625100520882994726610735104) := by decide +kernel
def result : Bool × Nat :=
  let t := panel 0 :: panel 1 :: panel 2 :: panel 3 :: panel 4 :: panel 5 :: panel 6 :: panel 7 :: panel 8 :: panel 9 :: panel 10 :: panel 11 :: panel 12 :: panel 13 :: panel 14 :: panel 15 :: panel 16 :: panel 17 :: panel 18 :: panel 19 :: panel 20 :: panel 21 :: panel 22 :: panel 23 :: panel 24 :: panel 25 :: panel 26 :: panel 27 :: panel 28 :: panel 29 :: panel 30 :: panel 31 :: panel 32 :: panel 33 :: panel 34 :: panel 35 :: panel 36 :: panel 37 :: panel 38 :: []
  (t.all Prod.fst, (t.map Prod.snd).sum)
theorem totals : result = (true,334519679745950606175218061321351525708) := by
  unfold result
  rw [eq0,eq1,eq2,eq3,eq4,eq5,eq6,eq7,eq8,eq9,eq10,eq11,eq12,eq13,eq14,eq15,eq16,eq17,eq18,eq19,eq20,eq21,eq22,eq23,eq24,eq25,eq26,eq27,eq28,eq29,eq30,eq31,eq32,eq33,eq34,eq35,eq36,eq37,eq38]
  decide +kernel
theorem bound : result.1 = true ∧
    result.2 * 10^15 ≤ 103317*(360*10^39)*16*562123 ∧
    103317*116 ≤ 119848*100 := by
  rw [totals]
  decide +kernel
#print axioms bound
end Signed.RightCost
