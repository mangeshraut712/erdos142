// Lean compiler output
// Module: CellEvaluator
// Imports: public import Init public meta import Init public import CellCheck
#include <lean/lean.h>
#if defined(__clang__)
#pragma clang diagnostic ignored "-Wunused-parameter"
#pragma clang diagnostic ignored "-Wunused-label"
#elif defined(__GNUC__) && !defined(__CLANG__)
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-label"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#endif
#ifdef __cplusplus
extern "C" {
#endif
lean_object* lean_nat_add(lean_object*, lean_object*);
lean_object* lean_nat_mul(lean_object*, lean_object*);
uint8_t lean_nat_dec_le(lean_object*, lean_object*);
lean_object* lean_nat_div(lean_object*, lean_object*);
lean_object* l_Signed_OrdinaryCells_tops(lean_object*, lean_object*, lean_object*);
uint8_t lean_nat_dec_lt(lean_object*, lean_object*);
lean_object* lean_nat_sub(lean_object*, lean_object*);
lean_object* lean_array_get_size(lean_object*);
lean_object* lean_array_fget_borrowed(lean_object*, lean_object*);
uint8_t l_Signed_OrdinaryCells_admits(lean_object*, lean_object*);
lean_object* l_Signed_OrdinaryCells_cell___boxed(lean_object*, lean_object*, lean_object*, lean_object*);
uint8_t lean_nat_dec_eq(lean_object*, lean_object*);
lean_object* lean_mk_empty_array_with_capacity(lean_object*);
lean_object* lean_array_push(lean_object*, lean_object*);
lean_object* lean_array_fget(lean_object*, lean_object*);
lean_object* l_List_range(lean_object*);
lean_object* l_List_reverse___redArg(lean_object*);
static const lean_array_object l_Signed_Lower_scan___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_array_object) + sizeof(void*)*1, .m_other = 0, .m_tag = 246}, .m_size = 1, .m_capacity = 1, .m_data = {((lean_object*)(((size_t)(0) << 1) | 1))}};
static const lean_object* l_Signed_Lower_scan___closed__0 = (const lean_object*)&l_Signed_Lower_scan___closed__0_value;
LEAN_EXPORT lean_object* l_Signed_Lower_scan(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_scan___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_mapTR_loop___at___00Signed_Lower_tallyNat_spec__0(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_foldr___at___00List_sum___at___00Signed_Lower_tallyNat_spec__1_spec__1(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_foldr___at___00List_sum___at___00Signed_Lower_tallyNat_spec__1_spec__1___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_sum___at___00Signed_Lower_tallyNat_spec__1(lean_object*);
LEAN_EXPORT lean_object* l_List_sum___at___00Signed_Lower_tallyNat_spec__1___boxed(lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_tallyNat(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_money(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_money___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_fastRect(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_fastRect___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_fastRow(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_fast(lean_object*);
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter___redArg(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter___redArg___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter___boxed(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_Lower_scan(lean_object* v_f_5_, lean_object* v_x_6_){
_start:
{
lean_object* v_zero_7_; uint8_t v_isZero_8_; 
v_zero_7_ = lean_unsigned_to_nat(0u);
v_isZero_8_ = lean_nat_dec_eq(v_x_6_, v_zero_7_);
if (v_isZero_8_ == 1)
{
lean_object* v___x_9_; 
lean_dec_ref(v_f_5_);
v___x_9_ = ((lean_object*)(l_Signed_Lower_scan___closed__0));
return v___x_9_;
}
else
{
lean_object* v_one_10_; lean_object* v_n_11_; lean_object* v_v_12_; lean_object* v___y_14_; lean_object* v___x_18_; uint8_t v___x_19_; 
v_one_10_ = lean_unsigned_to_nat(1u);
v_n_11_ = lean_nat_sub(v_x_6_, v_one_10_);
lean_inc_ref(v_f_5_);
v_v_12_ = l_Signed_Lower_scan(v_f_5_, v_n_11_);
v___x_18_ = lean_array_get_size(v_v_12_);
v___x_19_ = lean_nat_dec_lt(v_n_11_, v___x_18_);
if (v___x_19_ == 0)
{
v___y_14_ = v_zero_7_;
goto v___jp_13_;
}
else
{
lean_object* v___x_20_; 
v___x_20_ = lean_array_fget(v_v_12_, v_n_11_);
v___y_14_ = v___x_20_;
goto v___jp_13_;
}
v___jp_13_:
{
lean_object* v___x_15_; lean_object* v___x_16_; lean_object* v___x_17_; 
v___x_15_ = lean_apply_1(v_f_5_, v_n_11_);
v___x_16_ = lean_nat_add(v___y_14_, v___x_15_);
lean_dec(v___x_15_);
lean_dec(v___y_14_);
v___x_17_ = lean_array_push(v_v_12_, v___x_16_);
return v___x_17_;
}
}
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_scan___boxed(lean_object* v_f_21_, lean_object* v_x_22_){
_start:
{
lean_object* v_res_23_; 
v_res_23_ = l_Signed_Lower_scan(v_f_21_, v_x_22_);
lean_dec(v_x_22_);
return v_res_23_;
}
}
LEAN_EXPORT lean_object* l_List_mapTR_loop___at___00Signed_Lower_tallyNat_spec__0(lean_object* v_f_24_, lean_object* v_a_25_, lean_object* v_a_26_){
_start:
{
if (lean_obj_tag(v_a_25_) == 0)
{
lean_object* v___x_27_; 
lean_dec_ref(v_f_24_);
v___x_27_ = l_List_reverse___redArg(v_a_26_);
return v___x_27_;
}
else
{
lean_object* v_head_28_; lean_object* v_tail_29_; lean_object* v___x_31_; uint8_t v_isShared_32_; uint8_t v_isSharedCheck_38_; 
v_head_28_ = lean_ctor_get(v_a_25_, 0);
v_tail_29_ = lean_ctor_get(v_a_25_, 1);
v_isSharedCheck_38_ = !lean_is_exclusive(v_a_25_);
if (v_isSharedCheck_38_ == 0)
{
v___x_31_ = v_a_25_;
v_isShared_32_ = v_isSharedCheck_38_;
goto v_resetjp_30_;
}
else
{
lean_inc(v_tail_29_);
lean_inc(v_head_28_);
lean_dec(v_a_25_);
v___x_31_ = lean_box(0);
v_isShared_32_ = v_isSharedCheck_38_;
goto v_resetjp_30_;
}
v_resetjp_30_:
{
lean_object* v___x_33_; lean_object* v___x_35_; 
lean_inc_ref(v_f_24_);
v___x_33_ = lean_apply_1(v_f_24_, v_head_28_);
if (v_isShared_32_ == 0)
{
lean_ctor_set(v___x_31_, 1, v_a_26_);
lean_ctor_set(v___x_31_, 0, v___x_33_);
v___x_35_ = v___x_31_;
goto v_reusejp_34_;
}
else
{
lean_object* v_reuseFailAlloc_37_; 
v_reuseFailAlloc_37_ = lean_alloc_ctor(1, 2, 0);
lean_ctor_set(v_reuseFailAlloc_37_, 0, v___x_33_);
lean_ctor_set(v_reuseFailAlloc_37_, 1, v_a_26_);
v___x_35_ = v_reuseFailAlloc_37_;
goto v_reusejp_34_;
}
v_reusejp_34_:
{
v_a_25_ = v_tail_29_;
v_a_26_ = v___x_35_;
goto _start;
}
}
}
}
}
LEAN_EXPORT lean_object* l_List_foldr___at___00List_sum___at___00Signed_Lower_tallyNat_spec__1_spec__1(lean_object* v_init_39_, lean_object* v_x_40_){
_start:
{
if (lean_obj_tag(v_x_40_) == 0)
{
lean_inc(v_init_39_);
return v_init_39_;
}
else
{
lean_object* v_head_41_; lean_object* v_tail_42_; lean_object* v___x_43_; lean_object* v___x_44_; 
v_head_41_ = lean_ctor_get(v_x_40_, 0);
v_tail_42_ = lean_ctor_get(v_x_40_, 1);
v___x_43_ = l_List_foldr___at___00List_sum___at___00Signed_Lower_tallyNat_spec__1_spec__1(v_init_39_, v_tail_42_);
v___x_44_ = lean_nat_add(v_head_41_, v___x_43_);
lean_dec(v___x_43_);
return v___x_44_;
}
}
}
LEAN_EXPORT lean_object* l_List_foldr___at___00List_sum___at___00Signed_Lower_tallyNat_spec__1_spec__1___boxed(lean_object* v_init_45_, lean_object* v_x_46_){
_start:
{
lean_object* v_res_47_; 
v_res_47_ = l_List_foldr___at___00List_sum___at___00Signed_Lower_tallyNat_spec__1_spec__1(v_init_45_, v_x_46_);
lean_dec(v_x_46_);
lean_dec(v_init_45_);
return v_res_47_;
}
}
LEAN_EXPORT lean_object* l_List_sum___at___00Signed_Lower_tallyNat_spec__1(lean_object* v_l_48_){
_start:
{
lean_object* v___x_49_; lean_object* v___x_50_; 
v___x_49_ = lean_unsigned_to_nat(0u);
v___x_50_ = l_List_foldr___at___00List_sum___at___00Signed_Lower_tallyNat_spec__1_spec__1(v___x_49_, v_l_48_);
return v___x_50_;
}
}
LEAN_EXPORT lean_object* l_List_sum___at___00Signed_Lower_tallyNat_spec__1___boxed(lean_object* v_l_51_){
_start:
{
lean_object* v_res_52_; 
v_res_52_ = l_List_sum___at___00Signed_Lower_tallyNat_spec__1(v_l_51_);
lean_dec(v_l_51_);
return v_res_52_;
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_tallyNat(lean_object* v_f_53_, lean_object* v_m_54_){
_start:
{
lean_object* v___x_55_; lean_object* v___x_56_; lean_object* v___x_57_; lean_object* v___x_58_; 
v___x_55_ = l_List_range(v_m_54_);
v___x_56_ = lean_box(0);
v___x_57_ = l_List_mapTR_loop___at___00Signed_Lower_tallyNat_spec__0(v_f_53_, v___x_55_, v___x_56_);
v___x_58_ = l_List_sum___at___00Signed_Lower_tallyNat_spec__1(v___x_57_);
lean_dec(v___x_57_);
return v___x_58_;
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_money(lean_object* v_v_59_, lean_object* v_b_60_, lean_object* v_j_61_){
_start:
{
lean_object* v___y_63_; lean_object* v___y_64_; lean_object* v___x_69_; lean_object* v___y_71_; lean_object* v___y_74_; uint8_t v___x_79_; 
v___x_69_ = lean_unsigned_to_nat(5640u);
v___x_79_ = lean_nat_dec_le(v___x_69_, v_j_61_);
if (v___x_79_ == 0)
{
v___y_74_ = v_j_61_;
goto v___jp_73_;
}
else
{
v___y_74_ = v___x_69_;
goto v___jp_73_;
}
v___jp_62_:
{
lean_object* v___x_65_; uint8_t v___x_66_; 
v___x_65_ = lean_array_get_size(v_v_59_);
v___x_66_ = lean_nat_dec_lt(v___y_64_, v___x_65_);
if (v___x_66_ == 0)
{
lean_inc(v___y_63_);
return v___y_63_;
}
else
{
lean_object* v___x_67_; lean_object* v___x_68_; 
v___x_67_ = lean_array_fget_borrowed(v_v_59_, v___y_64_);
v___x_68_ = lean_nat_sub(v___y_63_, v___x_67_);
return v___x_68_;
}
}
v___jp_70_:
{
uint8_t v___x_72_; 
v___x_72_ = lean_nat_dec_le(v___x_69_, v_b_60_);
if (v___x_72_ == 0)
{
v___y_63_ = v___y_71_;
v___y_64_ = v_b_60_;
goto v___jp_62_;
}
else
{
v___y_63_ = v___y_71_;
v___y_64_ = v___x_69_;
goto v___jp_62_;
}
}
v___jp_73_:
{
lean_object* v___x_75_; uint8_t v___x_76_; 
v___x_75_ = lean_array_get_size(v_v_59_);
v___x_76_ = lean_nat_dec_lt(v___y_74_, v___x_75_);
if (v___x_76_ == 0)
{
lean_object* v___x_77_; 
v___x_77_ = lean_unsigned_to_nat(0u);
v___y_71_ = v___x_77_;
goto v___jp_70_;
}
else
{
lean_object* v___x_78_; 
v___x_78_ = lean_array_fget_borrowed(v_v_59_, v___y_74_);
v___y_71_ = v___x_78_;
goto v___jp_70_;
}
}
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_money___boxed(lean_object* v_v_80_, lean_object* v_b_81_, lean_object* v_j_82_){
_start:
{
lean_object* v_res_83_; 
v_res_83_ = l_Signed_Lower_money(v_v_80_, v_b_81_, v_j_82_);
lean_dec(v_j_82_);
lean_dec(v_b_81_);
lean_dec_ref(v_v_80_);
return v_res_83_;
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_fastRect(lean_object* v_v_84_, lean_object* v_a_85_, lean_object* v_r_86_){
_start:
{
lean_object* v___x_87_; lean_object* v___x_88_; lean_object* v___x_89_; lean_object* v___x_90_; lean_object* v___x_91_; lean_object* v___x_92_; lean_object* v___x_93_; lean_object* v___x_94_; uint8_t v___x_95_; 
v___x_87_ = lean_unsigned_to_nat(1u);
v___x_88_ = lean_unsigned_to_nat(1169u);
v___x_89_ = lean_nat_add(v_r_86_, v___x_87_);
v___x_90_ = lean_nat_mul(v___x_88_, v___x_89_);
lean_dec(v___x_89_);
v___x_91_ = lean_unsigned_to_nat(1000u);
v___x_92_ = lean_nat_mul(v___x_91_, v_a_85_);
v___x_93_ = lean_unsigned_to_nat(3240000u);
v___x_94_ = lean_nat_add(v___x_92_, v___x_93_);
lean_dec(v___x_92_);
v___x_95_ = lean_nat_dec_le(v___x_90_, v___x_94_);
if (v___x_95_ == 0)
{
lean_object* v___x_96_; 
lean_dec(v___x_94_);
lean_dec(v___x_90_);
lean_dec(v_r_86_);
lean_dec(v_a_85_);
v___x_96_ = lean_unsigned_to_nat(0u);
return v___x_96_;
}
else
{
lean_object* v___x_97_; lean_object* v___x_98_; lean_object* v___x_99_; lean_object* v___x_100_; lean_object* v___x_101_; lean_object* v___x_102_; lean_object* v___x_103_; lean_object* v___x_104_; lean_object* v_u_105_; lean_object* v_t_106_; lean_object* v_snd_107_; lean_object* v_fst_108_; lean_object* v_fst_109_; lean_object* v_snd_110_; lean_object* v___x_111_; uint8_t v___x_112_; 
v___x_97_ = lean_unsigned_to_nat(564000u);
v___x_98_ = lean_unsigned_to_nat(1414u);
v___x_99_ = lean_nat_add(v_a_85_, v___x_87_);
v___x_100_ = lean_nat_mul(v___x_98_, v___x_99_);
lean_dec(v___x_99_);
v___x_101_ = lean_unsigned_to_nat(9u);
v___x_102_ = lean_nat_add(v___x_100_, v___x_101_);
lean_dec(v___x_100_);
v___x_103_ = lean_unsigned_to_nat(10u);
v___x_104_ = lean_nat_div(v___x_102_, v___x_103_);
lean_dec(v___x_102_);
v_u_105_ = lean_nat_add(v___x_97_, v___x_104_);
lean_dec(v___x_104_);
lean_inc(v_r_86_);
v_t_106_ = l_Signed_OrdinaryCells_tops(v_a_85_, v_r_86_, v_u_105_);
v_snd_107_ = lean_ctor_get(v_t_106_, 1);
lean_inc(v_snd_107_);
v_fst_108_ = lean_ctor_get(v_t_106_, 0);
lean_inc(v_fst_108_);
lean_dec_ref(v_t_106_);
v_fst_109_ = lean_ctor_get(v_snd_107_, 0);
lean_inc(v_fst_109_);
v_snd_110_ = lean_ctor_get(v_snd_107_, 1);
lean_inc(v_snd_110_);
lean_dec(v_snd_107_);
v___x_111_ = lean_unsigned_to_nat(0u);
v___x_112_ = lean_nat_dec_lt(v___x_111_, v_snd_110_);
lean_dec(v_snd_110_);
if (v___x_112_ == 0)
{
lean_dec(v_fst_109_);
lean_dec(v_fst_108_);
lean_dec(v_u_105_);
lean_dec(v___x_94_);
lean_dec(v___x_90_);
lean_dec(v_r_86_);
return v___x_111_;
}
else
{
lean_object* v___x_113_; lean_object* v___x_114_; lean_object* v___x_115_; lean_object* v___x_116_; lean_object* v___x_117_; lean_object* v_b_118_; lean_object* v___x_119_; lean_object* v___x_120_; lean_object* v___y_122_; lean_object* v___x_126_; uint8_t v___x_127_; 
v___x_113_ = lean_unsigned_to_nat(101u);
v___x_114_ = lean_nat_add(v_u_105_, v___x_113_);
lean_dec(v_u_105_);
v___x_115_ = lean_unsigned_to_nat(1000000u);
v___x_116_ = lean_nat_sub(v___x_114_, v___x_115_);
lean_dec(v___x_114_);
v___x_117_ = lean_unsigned_to_nat(100u);
v_b_118_ = lean_nat_div(v___x_116_, v___x_117_);
lean_dec(v___x_116_);
v___x_119_ = l_Signed_Lower_money(v_v_84_, v_b_118_, v_fst_108_);
lean_dec(v_fst_108_);
v___x_120_ = lean_unsigned_to_nat(2u);
v___x_126_ = lean_nat_sub(v___x_94_, v___x_90_);
lean_dec(v___x_90_);
lean_dec(v___x_94_);
v___x_127_ = l_Signed_OrdinaryCells_admits(v___x_126_, v_r_86_);
lean_dec(v_r_86_);
lean_dec(v___x_126_);
if (v___x_127_ == 0)
{
lean_dec(v_fst_109_);
v___y_122_ = v___x_111_;
goto v___jp_121_;
}
else
{
v___y_122_ = v_fst_109_;
goto v___jp_121_;
}
v___jp_121_:
{
lean_object* v___x_123_; lean_object* v___x_124_; lean_object* v___x_125_; 
v___x_123_ = l_Signed_Lower_money(v_v_84_, v_b_118_, v___y_122_);
lean_dec(v___y_122_);
lean_dec(v_b_118_);
v___x_124_ = lean_nat_mul(v___x_120_, v___x_123_);
lean_dec(v___x_123_);
v___x_125_ = lean_nat_add(v___x_119_, v___x_124_);
lean_dec(v___x_124_);
lean_dec(v___x_119_);
return v___x_125_;
}
}
}
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_fastRect___boxed(lean_object* v_v_128_, lean_object* v_a_129_, lean_object* v_r_130_){
_start:
{
lean_object* v_res_131_; 
v_res_131_ = l_Signed_Lower_fastRect(v_v_128_, v_a_129_, v_r_130_);
lean_dec_ref(v_v_128_);
return v_res_131_;
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_fastRow(lean_object* v_row_132_, lean_object* v_a_133_){
_start:
{
lean_object* v___x_134_; lean_object* v___x_135_; lean_object* v___x_136_; lean_object* v___x_137_; lean_object* v___x_138_; lean_object* v___x_139_; lean_object* v___x_140_; lean_object* v___x_141_; lean_object* v_v_142_; lean_object* v___x_143_; lean_object* v___x_144_; lean_object* v___x_145_; 
v___x_134_ = lean_unsigned_to_nat(100u);
v___x_135_ = lean_nat_div(v_a_133_, v___x_134_);
lean_inc_ref(v_row_132_);
lean_inc(v___x_135_);
v___x_136_ = lean_apply_1(v_row_132_, v___x_135_);
v___x_137_ = lean_unsigned_to_nat(1u);
v___x_138_ = lean_nat_add(v___x_135_, v___x_137_);
lean_dec(v___x_135_);
v___x_139_ = lean_apply_1(v_row_132_, v___x_138_);
lean_inc(v_a_133_);
v___x_140_ = lean_alloc_closure((void*)(l_Signed_OrdinaryCells_cell___boxed), 4, 3);
lean_closure_set(v___x_140_, 0, v___x_136_);
lean_closure_set(v___x_140_, 1, v___x_139_);
lean_closure_set(v___x_140_, 2, v_a_133_);
v___x_141_ = lean_unsigned_to_nat(5640u);
v_v_142_ = l_Signed_Lower_scan(v___x_140_, v___x_141_);
v___x_143_ = lean_alloc_closure((void*)(l_Signed_Lower_fastRect___boxed), 3, 2);
lean_closure_set(v___x_143_, 0, v_v_142_);
lean_closure_set(v___x_143_, 1, v_a_133_);
v___x_144_ = lean_unsigned_to_nat(5000u);
v___x_145_ = l_Signed_Lower_tallyNat(v___x_143_, v___x_144_);
return v___x_145_;
}
}
LEAN_EXPORT lean_object* l_Signed_Lower_fast(lean_object* v_row_146_){
_start:
{
lean_object* v___x_147_; lean_object* v___x_148_; lean_object* v___x_149_; 
v___x_147_ = lean_alloc_closure((void*)(l_Signed_Lower_fastRow), 2, 1);
lean_closure_set(v___x_147_, 0, v_row_146_);
v___x_148_ = lean_unsigned_to_nat(5000u);
v___x_149_ = l_Signed_Lower_tallyNat(v___x_147_, v___x_148_);
return v___x_149_;
}
}
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter___redArg(lean_object* v_x_150_, lean_object* v_h__1_151_, lean_object* v_h__2_152_){
_start:
{
lean_object* v_zero_153_; uint8_t v_isZero_154_; 
v_zero_153_ = lean_unsigned_to_nat(0u);
v_isZero_154_ = lean_nat_dec_eq(v_x_150_, v_zero_153_);
if (v_isZero_154_ == 1)
{
lean_object* v___x_155_; lean_object* v___x_156_; 
lean_dec(v_h__2_152_);
v___x_155_ = lean_box(0);
v___x_156_ = lean_apply_1(v_h__1_151_, v___x_155_);
return v___x_156_;
}
else
{
lean_object* v_one_157_; lean_object* v_n_158_; lean_object* v___x_159_; 
lean_dec(v_h__1_151_);
v_one_157_ = lean_unsigned_to_nat(1u);
v_n_158_ = lean_nat_sub(v_x_150_, v_one_157_);
v___x_159_ = lean_apply_1(v_h__2_152_, v_n_158_);
return v___x_159_;
}
}
}
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter___redArg___boxed(lean_object* v_x_160_, lean_object* v_h__1_161_, lean_object* v_h__2_162_){
_start:
{
lean_object* v_res_163_; 
v_res_163_ = l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter___redArg(v_x_160_, v_h__1_161_, v_h__2_162_);
lean_dec(v_x_160_);
return v_res_163_;
}
}
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter(lean_object* v_motive_164_, lean_object* v_x_165_, lean_object* v_h__1_166_, lean_object* v_h__2_167_){
_start:
{
lean_object* v_zero_168_; uint8_t v_isZero_169_; 
v_zero_168_ = lean_unsigned_to_nat(0u);
v_isZero_169_ = lean_nat_dec_eq(v_x_165_, v_zero_168_);
if (v_isZero_169_ == 1)
{
lean_object* v___x_170_; lean_object* v___x_171_; 
lean_dec(v_h__2_167_);
v___x_170_ = lean_box(0);
v___x_171_ = lean_apply_1(v_h__1_166_, v___x_170_);
return v___x_171_;
}
else
{
lean_object* v_one_172_; lean_object* v_n_173_; lean_object* v___x_174_; 
lean_dec(v_h__1_166_);
v_one_172_ = lean_unsigned_to_nat(1u);
v_n_173_ = lean_nat_sub(v_x_165_, v_one_172_);
v___x_174_ = lean_apply_1(v_h__2_167_, v_n_173_);
return v___x_174_;
}
}
}
LEAN_EXPORT lean_object* l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter___boxed(lean_object* v_motive_175_, lean_object* v_x_176_, lean_object* v_h__1_177_, lean_object* v_h__2_178_){
_start:
{
lean_object* v_res_179_; 
v_res_179_ = l___private_CellEvaluator_0__Signed_Lower_scan_match__1_splitter(v_motive_175_, v_x_176_, v_h__1_177_, v_h__2_178_);
lean_dec(v_x_176_);
return v_res_179_;
}
}
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_CellCheck(uint8_t builtin);
void lean_initialize_runtime_module();
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_CellEvaluator(uint8_t builtin) {
lean_object * res;
if (_G_initialized) return lean_io_result_mk_ok(lean_box(0));
_G_initialized = true;
lean_initialize_runtime_module();
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
res = initialize_CellCheck(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
