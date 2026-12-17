// Lean compiler output
// Module: CheckCells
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
uint8_t lean_nat_dec_lt(lean_object*, lean_object*);
lean_object* lean_string_utf8_byte_size(lean_object*);
lean_object* l_String_Slice_trimAscii(lean_object*);
lean_object* l_String_Slice_toString(lean_object*);
lean_object* l_String_splitOnAux(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
lean_object* lean_mk_empty_array_with_capacity(lean_object*);
lean_object* lean_array_to_list(lean_object*);
lean_object* l_String_Slice_toNat_x3f(lean_object*);
lean_object* lean_array_push(lean_object*, lean_object*);
lean_object* l_List_lengthTR___redArg(lean_object*);
uint8_t lean_nat_dec_eq(lean_object*, lean_object*);
lean_object* lean_array_mk(lean_object*);
lean_object* lean_nat_add(lean_object*, lean_object*);
lean_object* lean_string_push(lean_object*, uint32_t);
lean_object* lean_get_stdout();
lean_object* lean_get_stdin();
lean_object* l_Signed_OrdinaryCells_compute(lean_object*, lean_object*);
lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg(lean_object*);
lean_object* l_Std_Format_pretty(lean_object*, lean_object*, lean_object*, lean_object*);
lean_object* l_Signed_OrdinaryCells_awarded(lean_object*);
lean_object* l_Nat_reprFast(lean_object*);
lean_object* lean_string_append(lean_object*, lean_object*);
lean_object* l_List_head_x3f___redArg(lean_object*);
LEAN_EXPORT lean_object* l_List_filterMapTR_go___at___00main_spec__0(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_filterMapTR_go___at___00main_spec__0___boxed(lean_object*, lean_object*);
static const lean_string_object l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 2, .m_capacity = 2, .m_length = 1, .m_data = " "};
static const lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__0 = (const lean_object*)&l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__0_value;
static const lean_array_object l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_array_object) + sizeof(void*)*0, .m_other = 0, .m_tag = 246}, .m_size = 0, .m_capacity = 0, .m_data = {}};
static const lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__1 = (const lean_object*)&l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__1_value;
static const lean_string_object l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__2_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 10, .m_capacity = 10, .m_length = 9, .m_data = "bad input"};
static const lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__2 = (const lean_object*)&l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__2_value;
static const lean_ctor_object l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__3_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 18}, .m_objs = {((lean_object*)&l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__2_value)}};
static const lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__3 = (const lean_object*)&l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__3_value;
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_IO_print___at___00IO_println___at___00main_spec__2_spec__2(lean_object*);
LEAN_EXPORT lean_object* l_IO_print___at___00IO_println___at___00main_spec__2_spec__2___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__3(lean_object*);
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__3___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__2(lean_object*);
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__2___boxed(lean_object*, lean_object*);
static const lean_string_object l_main___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 16, .m_capacity = 16, .m_length = 15, .m_data = "cell regression"};
static const lean_object* l_main___closed__0 = (const lean_object*)&l_main___closed__0_value;
static const lean_ctor_object l_main___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 18}, .m_objs = {((lean_object*)&l_main___closed__0_value)}};
static const lean_object* l_main___closed__1 = (const lean_object*)&l_main___closed__1_value;
static const lean_array_object l_main___closed__2_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_array_object) + sizeof(void*)*0, .m_other = 0, .m_tag = 246}, .m_size = 0, .m_capacity = 0, .m_data = {}};
static const lean_object* l_main___closed__2 = (const lean_object*)&l_main___closed__2_value;
static const lean_ctor_object l_main___closed__3_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*3 + 0, .m_other = 3, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)(((size_t)(51) << 1) | 1)),((lean_object*)(((size_t)(1) << 1) | 1))}};
static const lean_object* l_main___closed__3 = (const lean_object*)&l_main___closed__3_value;
static const lean_string_object l_main___closed__4_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 8, .m_capacity = 8, .m_length = 7, .m_data = "credit "};
static const lean_object* l_main___closed__4 = (const lean_object*)&l_main___closed__4_value;
static const lean_string_object l_main___closed__5_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 5, .m_capacity = 5, .m_length = 4, .m_data = "5000"};
static const lean_object* l_main___closed__5 = (const lean_object*)&l_main___closed__5_value;
LEAN_EXPORT lean_object* _lean_main(lean_object*);
LEAN_EXPORT lean_object* l_main___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_filterMapTR_go___at___00main_spec__0(lean_object* v_a_1_, lean_object* v_a_2_){
_start:
{
if (lean_obj_tag(v_a_1_) == 0)
{
lean_object* v___x_3_; 
v___x_3_ = lean_array_to_list(v_a_2_);
return v___x_3_;
}
else
{
lean_object* v_head_4_; lean_object* v_tail_5_; lean_object* v___x_6_; lean_object* v___x_7_; lean_object* v___x_8_; lean_object* v___x_9_; 
v_head_4_ = lean_ctor_get(v_a_1_, 0);
v_tail_5_ = lean_ctor_get(v_a_1_, 1);
v___x_6_ = lean_unsigned_to_nat(0u);
v___x_7_ = lean_string_utf8_byte_size(v_head_4_);
lean_inc(v_head_4_);
v___x_8_ = lean_alloc_ctor(0, 3, 0);
lean_ctor_set(v___x_8_, 0, v_head_4_);
lean_ctor_set(v___x_8_, 1, v___x_6_);
lean_ctor_set(v___x_8_, 2, v___x_7_);
v___x_9_ = l_String_Slice_toNat_x3f(v___x_8_);
lean_dec_ref_known(v___x_8_, 3);
if (lean_obj_tag(v___x_9_) == 0)
{
v_a_1_ = v_tail_5_;
goto _start;
}
else
{
lean_object* v_val_11_; lean_object* v___x_12_; 
v_val_11_ = lean_ctor_get(v___x_9_, 0);
lean_inc(v_val_11_);
lean_dec_ref_known(v___x_9_, 1);
v___x_12_ = lean_array_push(v_a_2_, v_val_11_);
v_a_1_ = v_tail_5_;
v_a_2_ = v___x_12_;
goto _start;
}
}
}
}
LEAN_EXPORT lean_object* l_List_filterMapTR_go___at___00main_spec__0___boxed(lean_object* v_a_14_, lean_object* v_a_15_){
_start:
{
lean_object* v_res_16_; 
v_res_16_ = l_List_filterMapTR_go___at___00main_spec__0(v_a_14_, v_a_15_);
lean_dec(v_a_14_);
return v_res_16_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg(lean_object* v_val_23_, lean_object* v_range_24_, lean_object* v_b_25_, lean_object* v_i_26_){
_start:
{
lean_object* v_stop_28_; lean_object* v_step_29_; uint8_t v___x_30_; 
v_stop_28_ = lean_ctor_get(v_range_24_, 1);
v_step_29_ = lean_ctor_get(v_range_24_, 2);
v___x_30_ = lean_nat_dec_lt(v_i_26_, v_stop_28_);
if (v___x_30_ == 0)
{
lean_object* v___x_31_; 
lean_dec(v_i_26_);
lean_dec_ref(v_val_23_);
v___x_31_ = lean_alloc_ctor(0, 1, 0);
lean_ctor_set(v___x_31_, 0, v_b_25_);
return v___x_31_;
}
else
{
lean_object* v_getLine_32_; lean_object* v___x_33_; 
v_getLine_32_ = lean_ctor_get(v_val_23_, 3);
lean_inc_ref(v_getLine_32_);
v___x_33_ = lean_apply_1(v_getLine_32_, lean_box(0));
if (lean_obj_tag(v___x_33_) == 0)
{
lean_object* v_a_34_; lean_object* v___x_36_; uint8_t v_isShared_37_; uint8_t v_isSharedCheck_59_; 
v_a_34_ = lean_ctor_get(v___x_33_, 0);
v_isSharedCheck_59_ = !lean_is_exclusive(v___x_33_);
if (v_isSharedCheck_59_ == 0)
{
v___x_36_ = v___x_33_;
v_isShared_37_ = v_isSharedCheck_59_;
goto v_resetjp_35_;
}
else
{
lean_inc(v_a_34_);
lean_dec(v___x_33_);
v___x_36_ = lean_box(0);
v_isShared_37_ = v_isSharedCheck_59_;
goto v_resetjp_35_;
}
v_resetjp_35_:
{
lean_object* v___x_38_; lean_object* v___x_39_; lean_object* v___x_40_; lean_object* v___x_41_; lean_object* v___x_42_; lean_object* v___x_43_; lean_object* v___x_44_; lean_object* v___x_45_; lean_object* v___x_46_; lean_object* v___x_47_; lean_object* v___x_48_; lean_object* v___x_49_; uint8_t v___x_50_; 
v___x_38_ = lean_unsigned_to_nat(0u);
v___x_39_ = lean_string_utf8_byte_size(v_a_34_);
v___x_40_ = lean_alloc_ctor(0, 3, 0);
lean_ctor_set(v___x_40_, 0, v_a_34_);
lean_ctor_set(v___x_40_, 1, v___x_38_);
lean_ctor_set(v___x_40_, 2, v___x_39_);
v___x_41_ = l_String_Slice_trimAscii(v___x_40_);
v___x_42_ = l_String_Slice_toString(v___x_41_);
lean_dec_ref(v___x_41_);
v___x_43_ = ((lean_object*)(l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__0));
v___x_44_ = lean_box(0);
v___x_45_ = l_String_splitOnAux(v___x_42_, v___x_43_, v___x_38_, v___x_38_, v___x_38_, v___x_44_);
lean_dec_ref(v___x_42_);
v___x_46_ = ((lean_object*)(l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__1));
v___x_47_ = l_List_filterMapTR_go___at___00main_spec__0(v___x_45_, v___x_46_);
lean_dec(v___x_45_);
v___x_48_ = l_List_lengthTR___redArg(v___x_47_);
v___x_49_ = lean_unsigned_to_nat(565u);
v___x_50_ = lean_nat_dec_eq(v___x_48_, v___x_49_);
lean_dec(v___x_48_);
if (v___x_50_ == 0)
{
lean_object* v___x_51_; lean_object* v___x_53_; 
lean_dec(v___x_47_);
lean_dec(v_i_26_);
lean_dec_ref(v_b_25_);
lean_dec_ref(v_val_23_);
v___x_51_ = ((lean_object*)(l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___closed__3));
if (v_isShared_37_ == 0)
{
lean_ctor_set_tag(v___x_36_, 1);
lean_ctor_set(v___x_36_, 0, v___x_51_);
v___x_53_ = v___x_36_;
goto v_reusejp_52_;
}
else
{
lean_object* v_reuseFailAlloc_54_; 
v_reuseFailAlloc_54_ = lean_alloc_ctor(1, 1, 0);
lean_ctor_set(v_reuseFailAlloc_54_, 0, v___x_51_);
v___x_53_ = v_reuseFailAlloc_54_;
goto v_reusejp_52_;
}
v_reusejp_52_:
{
return v___x_53_;
}
}
else
{
lean_object* v___x_55_; lean_object* v___x_56_; lean_object* v___x_57_; 
lean_del_object(v___x_36_);
v___x_55_ = lean_array_mk(v___x_47_);
v___x_56_ = lean_array_push(v_b_25_, v___x_55_);
v___x_57_ = lean_nat_add(v_i_26_, v_step_29_);
lean_dec(v_i_26_);
v_b_25_ = v___x_56_;
v_i_26_ = v___x_57_;
goto _start;
}
}
}
else
{
lean_object* v_a_60_; lean_object* v___x_62_; uint8_t v_isShared_63_; uint8_t v_isSharedCheck_67_; 
lean_dec(v_i_26_);
lean_dec_ref(v_b_25_);
lean_dec_ref(v_val_23_);
v_a_60_ = lean_ctor_get(v___x_33_, 0);
v_isSharedCheck_67_ = !lean_is_exclusive(v___x_33_);
if (v_isSharedCheck_67_ == 0)
{
v___x_62_ = v___x_33_;
v_isShared_63_ = v_isSharedCheck_67_;
goto v_resetjp_61_;
}
else
{
lean_inc(v_a_60_);
lean_dec(v___x_33_);
v___x_62_ = lean_box(0);
v_isShared_63_ = v_isSharedCheck_67_;
goto v_resetjp_61_;
}
v_resetjp_61_:
{
lean_object* v___x_65_; 
if (v_isShared_63_ == 0)
{
v___x_65_ = v___x_62_;
goto v_reusejp_64_;
}
else
{
lean_object* v_reuseFailAlloc_66_; 
v_reuseFailAlloc_66_ = lean_alloc_ctor(1, 1, 0);
lean_ctor_set(v_reuseFailAlloc_66_, 0, v_a_60_);
v___x_65_ = v_reuseFailAlloc_66_;
goto v_reusejp_64_;
}
v_reusejp_64_:
{
return v___x_65_;
}
}
}
}
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg___boxed(lean_object* v_val_68_, lean_object* v_range_69_, lean_object* v_b_70_, lean_object* v_i_71_, lean_object* v___y_72_){
_start:
{
lean_object* v_res_73_; 
v_res_73_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg(v_val_68_, v_range_69_, v_b_70_, v_i_71_);
lean_dec_ref(v_range_69_);
return v_res_73_;
}
}
LEAN_EXPORT lean_object* l_IO_print___at___00IO_println___at___00main_spec__2_spec__2(lean_object* v_s_74_){
_start:
{
lean_object* v___x_76_; lean_object* v_putStr_77_; lean_object* v___x_78_; 
v___x_76_ = lean_get_stdout();
v_putStr_77_ = lean_ctor_get(v___x_76_, 4);
lean_inc_ref(v_putStr_77_);
lean_dec_ref(v___x_76_);
v___x_78_ = lean_apply_2(v_putStr_77_, v_s_74_, lean_box(0));
return v___x_78_;
}
}
LEAN_EXPORT lean_object* l_IO_print___at___00IO_println___at___00main_spec__2_spec__2___boxed(lean_object* v_s_79_, lean_object* v_a_80_){
_start:
{
lean_object* v_res_81_; 
v_res_81_ = l_IO_print___at___00IO_println___at___00main_spec__2_spec__2(v_s_79_);
return v_res_81_;
}
}
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__3(lean_object* v_s_82_){
_start:
{
uint32_t v___x_84_; lean_object* v___x_85_; lean_object* v___x_86_; 
v___x_84_ = 10;
v___x_85_ = lean_string_push(v_s_82_, v___x_84_);
v___x_86_ = l_IO_print___at___00IO_println___at___00main_spec__2_spec__2(v___x_85_);
return v___x_86_;
}
}
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__3___boxed(lean_object* v_s_87_, lean_object* v_a_88_){
_start:
{
lean_object* v_res_89_; 
v_res_89_ = l_IO_println___at___00main_spec__3(v_s_87_);
return v_res_89_;
}
}
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__2(lean_object* v_s_90_){
_start:
{
lean_object* v___x_92_; lean_object* v___x_93_; lean_object* v___x_94_; uint32_t v___x_95_; lean_object* v___x_96_; lean_object* v___x_97_; 
v___x_92_ = lean_unsigned_to_nat(120u);
v___x_93_ = lean_unsigned_to_nat(0u);
v___x_94_ = l_Std_Format_pretty(v_s_90_, v___x_92_, v___x_93_, v___x_93_);
v___x_95_ = 10;
v___x_96_ = lean_string_push(v___x_94_, v___x_95_);
v___x_97_ = l_IO_print___at___00IO_println___at___00main_spec__2_spec__2(v___x_96_);
return v___x_97_;
}
}
LEAN_EXPORT lean_object* l_IO_println___at___00main_spec__2___boxed(lean_object* v_s_98_, lean_object* v_a_99_){
_start:
{
lean_object* v_res_100_; 
v_res_100_ = l_IO_println___at___00main_spec__2(v_s_98_);
return v_res_100_;
}
}
LEAN_EXPORT lean_object* _lean_main(lean_object* v_args_112_){
_start:
{
uint8_t v___y_118_; lean_object* v___y_122_; uint8_t v___y_123_; lean_object* v___y_124_; uint8_t v___y_125_; lean_object* v___y_138_; lean_object* v___y_170_; lean_object* v___x_177_; 
v___x_177_ = l_List_head_x3f___redArg(v_args_112_);
lean_dec(v_args_112_);
if (lean_obj_tag(v___x_177_) == 0)
{
lean_object* v___x_178_; 
v___x_178_ = ((lean_object*)(l_main___closed__5));
v___y_170_ = v___x_178_;
goto v___jp_169_;
}
else
{
lean_object* v_val_179_; 
v_val_179_ = lean_ctor_get(v___x_177_, 0);
lean_inc(v_val_179_);
lean_dec_ref_known(v___x_177_, 1);
v___y_170_ = v_val_179_;
goto v___jp_169_;
}
v___jp_114_:
{
lean_object* v___x_115_; lean_object* v___x_116_; 
v___x_115_ = lean_box(0);
v___x_116_ = lean_alloc_ctor(0, 1, 0);
lean_ctor_set(v___x_116_, 0, v___x_115_);
return v___x_116_;
}
v___jp_117_:
{
if (v___y_118_ == 0)
{
goto v___jp_114_;
}
else
{
lean_object* v___x_119_; lean_object* v___x_120_; 
v___x_119_ = ((lean_object*)(l_main___closed__1));
v___x_120_ = lean_alloc_ctor(1, 1, 0);
lean_ctor_set(v___x_120_, 0, v___x_119_);
return v___x_120_;
}
}
v___jp_121_:
{
if (v___y_125_ == 0)
{
lean_dec_ref(v___y_124_);
lean_dec(v___y_122_);
v___y_118_ = v___y_123_;
goto v___jp_117_;
}
else
{
lean_object* v_n2_126_; lean_object* v_slack_127_; lean_object* v_highest_128_; lean_object* v___x_129_; uint8_t v___x_130_; 
v_n2_126_ = lean_ctor_get(v___y_124_, 2);
lean_inc(v_n2_126_);
v_slack_127_ = lean_ctor_get(v___y_124_, 4);
lean_inc(v_slack_127_);
v_highest_128_ = lean_ctor_get(v___y_124_, 5);
lean_inc(v_highest_128_);
lean_dec_ref(v___y_124_);
v___x_129_ = lean_unsigned_to_nat(1746591941u);
v___x_130_ = lean_nat_dec_eq(v_n2_126_, v___x_129_);
lean_dec(v_n2_126_);
if (v___x_130_ == 0)
{
lean_dec(v_highest_128_);
lean_dec(v_slack_127_);
lean_dec(v___y_122_);
v___y_118_ = v___y_123_;
goto v___jp_117_;
}
else
{
lean_object* v___x_131_; uint8_t v___x_132_; 
v___x_131_ = lean_unsigned_to_nat(35011u);
v___x_132_ = lean_nat_dec_eq(v_slack_127_, v___x_131_);
lean_dec(v_slack_127_);
if (v___x_132_ == 0)
{
lean_dec(v_highest_128_);
lean_dec(v___y_122_);
v___y_118_ = v___y_123_;
goto v___jp_117_;
}
else
{
lean_object* v___x_133_; uint8_t v___x_134_; 
v___x_133_ = lean_unsigned_to_nat(5640u);
v___x_134_ = lean_nat_dec_lt(v_highest_128_, v___x_133_);
lean_dec(v_highest_128_);
if (v___x_134_ == 0)
{
lean_dec(v___y_122_);
v___y_118_ = v___y_123_;
goto v___jp_117_;
}
else
{
lean_object* v___x_135_; uint8_t v___x_136_; 
v___x_135_ = lean_unsigned_to_nat(663671u);
v___x_136_ = lean_nat_dec_eq(v___y_122_, v___x_135_);
lean_dec(v___y_122_);
if (v___x_136_ == 0)
{
v___y_118_ = v___y_123_;
goto v___jp_117_;
}
else
{
goto v___jp_114_;
}
}
}
}
}
}
v___jp_137_:
{
lean_object* v___x_139_; lean_object* v___x_140_; lean_object* v___x_141_; lean_object* v___x_142_; lean_object* v___x_143_; 
v___x_139_ = lean_get_stdin();
v___x_140_ = lean_unsigned_to_nat(0u);
v___x_141_ = ((lean_object*)(l_main___closed__2));
v___x_142_ = ((lean_object*)(l_main___closed__3));
v___x_143_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg(v___x_139_, v___x_142_, v___x_141_, v___x_140_);
if (lean_obj_tag(v___x_143_) == 0)
{
lean_object* v_a_144_; lean_object* v___x_145_; lean_object* v___x_146_; lean_object* v___x_147_; 
v_a_144_ = lean_ctor_get(v___x_143_, 0);
lean_inc(v_a_144_);
lean_dec_ref_known(v___x_143_, 1);
lean_inc(v___y_138_);
v___x_145_ = l_Signed_OrdinaryCells_compute(v_a_144_, v___y_138_);
lean_dec(v_a_144_);
lean_inc_ref(v___x_145_);
v___x_146_ = l_Signed_OrdinaryCells_instReprTotals_repr___redArg(v___x_145_);
v___x_147_ = l_IO_println___at___00main_spec__2(v___x_146_);
if (lean_obj_tag(v___x_147_) == 0)
{
lean_object* v___x_148_; lean_object* v___x_149_; lean_object* v___x_150_; lean_object* v___x_151_; lean_object* v___x_152_; 
lean_dec_ref_known(v___x_147_, 1);
v___x_148_ = ((lean_object*)(l_main___closed__4));
v___x_149_ = l_Signed_OrdinaryCells_awarded(v___x_145_);
lean_inc(v___x_149_);
v___x_150_ = l_Nat_reprFast(v___x_149_);
v___x_151_ = lean_string_append(v___x_148_, v___x_150_);
lean_dec_ref(v___x_150_);
v___x_152_ = l_IO_println___at___00main_spec__3(v___x_151_);
if (lean_obj_tag(v___x_152_) == 0)
{
lean_object* v___x_153_; uint8_t v___x_154_; 
lean_dec_ref_known(v___x_152_, 1);
v___x_153_ = lean_unsigned_to_nat(5000u);
v___x_154_ = lean_nat_dec_eq(v___y_138_, v___x_153_);
lean_dec(v___y_138_);
if (v___x_154_ == 0)
{
lean_dec(v___x_149_);
lean_dec_ref(v___x_145_);
v___y_118_ = v___x_154_;
goto v___jp_117_;
}
else
{
lean_object* v_rects_155_; lean_object* v_n1_156_; lean_object* v___x_157_; uint8_t v___x_158_; 
v_rects_155_ = lean_ctor_get(v___x_145_, 0);
lean_inc(v_rects_155_);
v_n1_156_ = lean_ctor_get(v___x_145_, 1);
lean_inc(v_n1_156_);
v___x_157_ = lean_unsigned_to_nat(22095093u);
v___x_158_ = lean_nat_dec_eq(v_rects_155_, v___x_157_);
lean_dec(v_rects_155_);
if (v___x_158_ == 0)
{
lean_dec(v_n1_156_);
v___y_122_ = v___x_149_;
v___y_123_ = v___x_154_;
v___y_124_ = v___x_145_;
v___y_125_ = v___x_158_;
goto v___jp_121_;
}
else
{
lean_object* v___x_159_; uint8_t v___x_160_; 
v___x_159_ = lean_cstr_to_nat("39530464547");
v___x_160_ = lean_nat_dec_eq(v_n1_156_, v___x_159_);
lean_dec(v_n1_156_);
v___y_122_ = v___x_149_;
v___y_123_ = v___x_154_;
v___y_124_ = v___x_145_;
v___y_125_ = v___x_160_;
goto v___jp_121_;
}
}
}
else
{
lean_dec(v___x_149_);
lean_dec_ref(v___x_145_);
lean_dec(v___y_138_);
return v___x_152_;
}
}
else
{
lean_dec_ref(v___x_145_);
lean_dec(v___y_138_);
return v___x_147_;
}
}
else
{
lean_object* v_a_161_; lean_object* v___x_163_; uint8_t v_isShared_164_; uint8_t v_isSharedCheck_168_; 
lean_dec(v___y_138_);
v_a_161_ = lean_ctor_get(v___x_143_, 0);
v_isSharedCheck_168_ = !lean_is_exclusive(v___x_143_);
if (v_isSharedCheck_168_ == 0)
{
v___x_163_ = v___x_143_;
v_isShared_164_ = v_isSharedCheck_168_;
goto v_resetjp_162_;
}
else
{
lean_inc(v_a_161_);
lean_dec(v___x_143_);
v___x_163_ = lean_box(0);
v_isShared_164_ = v_isSharedCheck_168_;
goto v_resetjp_162_;
}
v_resetjp_162_:
{
lean_object* v___x_166_; 
if (v_isShared_164_ == 0)
{
v___x_166_ = v___x_163_;
goto v_reusejp_165_;
}
else
{
lean_object* v_reuseFailAlloc_167_; 
v_reuseFailAlloc_167_ = lean_alloc_ctor(1, 1, 0);
lean_ctor_set(v_reuseFailAlloc_167_, 0, v_a_161_);
v___x_166_ = v_reuseFailAlloc_167_;
goto v_reusejp_165_;
}
v_reusejp_165_:
{
return v___x_166_;
}
}
}
}
v___jp_169_:
{
lean_object* v___x_171_; lean_object* v___x_172_; lean_object* v___x_173_; lean_object* v___x_174_; 
v___x_171_ = lean_unsigned_to_nat(0u);
v___x_172_ = lean_string_utf8_byte_size(v___y_170_);
v___x_173_ = lean_alloc_ctor(0, 3, 0);
lean_ctor_set(v___x_173_, 0, v___y_170_);
lean_ctor_set(v___x_173_, 1, v___x_171_);
lean_ctor_set(v___x_173_, 2, v___x_172_);
v___x_174_ = l_String_Slice_toNat_x3f(v___x_173_);
lean_dec_ref_known(v___x_173_, 3);
if (lean_obj_tag(v___x_174_) == 0)
{
lean_object* v___x_175_; 
v___x_175_ = lean_unsigned_to_nat(5000u);
v___y_138_ = v___x_175_;
goto v___jp_137_;
}
else
{
lean_object* v_val_176_; 
v_val_176_ = lean_ctor_get(v___x_174_, 0);
lean_inc(v_val_176_);
lean_dec_ref_known(v___x_174_, 1);
v___y_138_ = v_val_176_;
goto v___jp_137_;
}
}
}
}
LEAN_EXPORT lean_object* l_main___boxed(lean_object* v_args_180_, lean_object* v_a_181_){
_start:
{
lean_object* v_res_182_; 
v_res_182_ = _lean_main(v_args_180_);
return v_res_182_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1(lean_object* v_val_183_, lean_object* v_range_184_, lean_object* v_b_185_, lean_object* v_i_186_, lean_object* v_hs_187_, lean_object* v_hl_188_){
_start:
{
lean_object* v___x_190_; 
v___x_190_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___redArg(v_val_183_, v_range_184_, v_b_185_, v_i_186_);
return v___x_190_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1___boxed(lean_object* v_val_191_, lean_object* v_range_192_, lean_object* v_b_193_, lean_object* v_i_194_, lean_object* v_hs_195_, lean_object* v_hl_196_, lean_object* v___y_197_){
_start:
{
lean_object* v_res_198_; 
v_res_198_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00main_spec__1(v_val_191_, v_range_192_, v_b_193_, v_i_194_, v_hs_195_, v_hl_196_);
lean_dec_ref(v_range_192_);
return v_res_198_;
}
}
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_CellCheck(uint8_t builtin);
void lean_initialize_runtime_module();
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_CheckCells(uint8_t builtin) {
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
char ** lean_setup_args(int argc, char ** argv);
#if defined(WIN32) || defined(_WIN32)
#include <windows.h>
#endif
lean_object* run_main(int argc, char ** argv) {
    lean_object* in = lean_box(0);
    int i = argc;
    while (i > 1) {
      lean_object* n;
      i--;
      n = lean_alloc_ctor(1,2,0); lean_ctor_set(n, 0, lean_mk_string(argv[i])); lean_ctor_set(n, 1, in);
      in = n;
    }
    return _lean_main(in);
}
int main(int argc, char ** argv) {
#if defined(WIN32) || defined(_WIN32)
  SetErrorMode(SEM_FAILCRITICALERRORS);
  SetConsoleOutputCP(CP_UTF8);
#endif
  lean_object* res;
  argv = lean_setup_args(argc, argv);
  res = initialize_CheckCells(1 /* builtin */);
  lean_io_mark_end_initialization();
  if (lean_io_result_is_ok(res)) {
    lean_dec_ref(res);
    lean_init_task_manager();
    res = lean_run_main(&run_main, argc, argv);
  }
  lean_finalize_task_manager();
  if (lean_io_result_is_ok(res)) {
    int ret = 0;
    lean_dec_ref(res);
    return ret;
  } else {
    lean_io_result_show_error(res);
    lean_dec_ref(res);
    return 1;
  }
}
#ifdef __cplusplus
}
#endif
