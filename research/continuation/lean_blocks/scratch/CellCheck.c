// Lean compiler output
// Module: CellCheck
// Imports: public import Init public meta import Init public import FormData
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
lean_object* lean_nat_mul(lean_object*, lean_object*);
lean_object* lean_nat_add(lean_object*, lean_object*);
uint8_t lean_nat_dec_le(lean_object*, lean_object*);
uint8_t lean_nat_dec_lt(lean_object*, lean_object*);
lean_object* lean_nat_sub(lean_object*, lean_object*);
lean_object* lean_nat_div(lean_object*, lean_object*);
lean_object* lean_array_get_size(lean_object*);
lean_object* lean_array_fget_borrowed(lean_object*, lean_object*);
lean_object* lean_nat_to_int(lean_object*);
lean_object* l_Nat_reprFast(lean_object*);
lean_object* lean_string_length(lean_object*);
extern lean_object* l_Signed_OrdinaryCells_charts;
lean_object* lean_int_add(lean_object*, lean_object*);
lean_object* lean_int_mul(lean_object*, lean_object*);
uint8_t lean_int_dec_lt(lean_object*, lean_object*);
uint8_t lean_int_dec_le(lean_object*, lean_object*);
lean_object* l_Int_toNat(lean_object*);
lean_object* lean_int_sub(lean_object*, lean_object*);
uint8_t lean_nat_dec_eq(lean_object*, lean_object*);
lean_object* lean_nat_mod(lean_object*, lean_object*);
lean_object* lean_array_push(lean_object*, lean_object*);
lean_object* lean_mk_empty_array_with_capacity(lean_object*);
static lean_once_cell_t l_Signed_OrdinaryCells_cutoff___closed__0_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_cutoff___closed__0;
static lean_once_cell_t l_Signed_OrdinaryCells_cutoff___closed__1_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_cutoff___closed__1;
static lean_once_cell_t l_Signed_OrdinaryCells_cutoff___closed__2_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_cutoff___closed__2;
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cutoff(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cutoff___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_foldl___at___00Signed_OrdinaryCells_knot_spec__0(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_foldl___at___00Signed_OrdinaryCells_knot_spec__0___boxed(lean_object*, lean_object*, lean_object*, lean_object*);
static lean_once_cell_t l_Signed_OrdinaryCells_knot___closed__0_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_knot___closed__0;
static lean_once_cell_t l_Signed_OrdinaryCells_knot___closed__1_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_knot___closed__1;
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_knot(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_knot___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_endpoint(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_endpoint___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___redArg(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___redArg___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static const lean_ctor_object l_Signed_OrdinaryCells_tops___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)(((size_t)(1000000) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_tops___closed__0 = (const lean_object*)&l_Signed_OrdinaryCells_tops___closed__0_value;
static const lean_ctor_object l_Signed_OrdinaryCells_tops___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_tops___closed__0_value)}};
static const lean_object* l_Signed_OrdinaryCells_tops___closed__1 = (const lean_object*)&l_Signed_OrdinaryCells_tops___closed__1_value;
static const lean_ctor_object l_Signed_OrdinaryCells_tops___closed__2_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_tops___closed__1_value)}};
static const lean_object* l_Signed_OrdinaryCells_tops___closed__2 = (const lean_object*)&l_Signed_OrdinaryCells_tops___closed__2_value;
static const lean_ctor_object l_Signed_OrdinaryCells_tops___closed__3_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_tops___closed__2_value)}};
static const lean_object* l_Signed_OrdinaryCells_tops___closed__3 = (const lean_object*)&l_Signed_OrdinaryCells_tops___closed__3_value;
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_tops(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_tops___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(500) << 1) | 1)),((lean_object*)(((size_t)(159) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__0 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__0_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(505) << 1) | 1)),((lean_object*)(((size_t)(151) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__1 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__1_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__2_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(520) << 1) | 1)),((lean_object*)(((size_t)(130) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__2 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__2_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__3_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(535) << 1) | 1)),((lean_object*)(((size_t)(111) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__3 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__3_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__4_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(540) << 1) | 1)),((lean_object*)(((size_t)(105) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__4 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__4_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__5_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(555) << 1) | 1)),((lean_object*)(((size_t)(88) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__5 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__5_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__6_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(565) << 1) | 1)),((lean_object*)(((size_t)(77) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__6 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__6_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__7_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(580) << 1) | 1)),((lean_object*)(((size_t)(61) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__7 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__7_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__8_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(600) << 1) | 1)),((lean_object*)(((size_t)(41) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__8 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__8_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__9_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(620) << 1) | 1)),((lean_object*)(((size_t)(22) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__9 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__9_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__10_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(640) << 1) | 1)),((lean_object*)(((size_t)(4) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__10 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__10_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__11_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(645) << 1) | 1)),((lean_object*)(((size_t)(0) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__11 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__11_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__12_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__11_value),((lean_object*)(((size_t)(0) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__12 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__12_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__13_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__10_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__12_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__13 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__13_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__14_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__9_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__13_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__14 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__14_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__15_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__8_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__14_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__15 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__15_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__16_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__7_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__15_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__16 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__16_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__17_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__6_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__16_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__17 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__17_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__18_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__5_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__17_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__18 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__18_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__19_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__4_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__18_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__19 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__19_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__20_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__3_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__19_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__20 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__20_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__21_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__2_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__20_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__21 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__21_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__22_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__1_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__21_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__22 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__22_value;
static const lean_ctor_object l_Signed_OrdinaryCells_widths___closed__23_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 1}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_widths___closed__0_value),((lean_object*)&l_Signed_OrdinaryCells_widths___closed__22_value)}};
static const lean_object* l_Signed_OrdinaryCells_widths___closed__23 = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__23_value;
LEAN_EXPORT const lean_object* l_Signed_OrdinaryCells_widths = (const lean_object*)&l_Signed_OrdinaryCells_widths___closed__23_value;
LEAN_EXPORT uint8_t l_List_any___at___00Signed_OrdinaryCells_admits_spec__0(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_List_any___at___00Signed_OrdinaryCells_admits_spec__0___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT uint8_t l_Signed_OrdinaryCells_admits(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_admits___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell___lam__0(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell___lam__0___boxed(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell___boxed(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___redArg(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___redArg___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static const lean_array_object l_Signed_OrdinaryCells_sums___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_array_object) + sizeof(void*)*1, .m_other = 0, .m_tag = 246}, .m_size = 1, .m_capacity = 1, .m_data = {((lean_object*)(((size_t)(0) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_sums___closed__0 = (const lean_object*)&l_Signed_OrdinaryCells_sums___closed__0_value;
static const lean_ctor_object l_Signed_OrdinaryCells_sums___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*3 + 0, .m_other = 3, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)(((size_t)(5640) << 1) | 1)),((lean_object*)(((size_t)(1) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_sums___closed__1 = (const lean_object*)&l_Signed_OrdinaryCells_sums___closed__1_value;
static const lean_ctor_object l_Signed_OrdinaryCells_sums___closed__2_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_sums___closed__0_value),((lean_object*)(((size_t)(0) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_sums___closed__2 = (const lean_object*)&l_Signed_OrdinaryCells_sums___closed__2_value;
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_sums(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_sums___boxed(lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 3, .m_capacity = 3, .m_length = 2, .m_data = "{ "};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__0 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__0_value;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 6, .m_capacity = 6, .m_length = 5, .m_data = "rects"};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__1 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__1_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__2_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__1_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__2 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__2_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__3_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 5}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__2_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__3 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__3_value;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__4_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 5, .m_capacity = 5, .m_length = 4, .m_data = " := "};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__4 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__4_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__5_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__4_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__5 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__5_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__6_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 5}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__3_value),((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__5_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__6 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__6_value;
static lean_once_cell_t l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__7_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__7;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__8_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 2, .m_capacity = 2, .m_length = 1, .m_data = ","};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__8 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__8_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__9_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__8_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__9 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__9_value;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__10_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 3, .m_capacity = 3, .m_length = 2, .m_data = "n1"};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__10 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__10_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__11_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__10_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__11 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__11_value;
static lean_once_cell_t l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__12_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__12;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__13_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 3, .m_capacity = 3, .m_length = 2, .m_data = "n2"};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__13 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__13_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__14_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__13_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__14 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__14_value;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__15_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 7, .m_capacity = 7, .m_length = 6, .m_data = "credit"};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__15 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__15_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__16_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__15_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__16 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__16_value;
static lean_once_cell_t l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__17_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__17;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__18_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 6, .m_capacity = 6, .m_length = 5, .m_data = "slack"};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__18 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__18_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__19_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__18_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__19 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__19_value;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__20_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 8, .m_capacity = 8, .m_length = 7, .m_data = "highest"};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__20 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__20_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__21_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__20_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__21 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__21_value;
static lean_once_cell_t l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__22_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__22;
static const lean_string_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__23_value = {.m_header = {.m_rc = 0, .m_cs_sz = 0, .m_other = 0, .m_tag = 249}, .m_size = 3, .m_capacity = 3, .m_length = 2, .m_data = " }"};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__23 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__23_value;
static lean_once_cell_t l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__24_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__24;
static lean_once_cell_t l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__25_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__25;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__26_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__0_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__26 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__26_value;
static const lean_ctor_object l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__27_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*1 + 0, .m_other = 1, .m_tag = 3}, .m_objs = {((lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__23_value)}};
static const lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__27 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__27_value;
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg(lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_instReprTotals_repr(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___boxed(lean_object*, lean_object*);
static const lean_closure_object l_Signed_OrdinaryCells_instReprTotals___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_closure_object) + sizeof(void*)*0, .m_other = 0, .m_tag = 245}, .m_fun = (void*)l_Signed_OrdinaryCells_instReprTotals_repr___boxed, .m_arity = 2, .m_num_fixed = 0, .m_objs = {} };
static const lean_object* l_Signed_OrdinaryCells_instReprTotals___closed__0 = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals___closed__0_value;
LEAN_EXPORT const lean_object* l_Signed_OrdinaryCells_instReprTotals = (const lean_object*)&l_Signed_OrdinaryCells_instReprTotals___closed__0_value;
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___lam__0(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___lam__0___boxed(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static const lean_ctor_object l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*3 + 0, .m_other = 3, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)(((size_t)(5000) << 1) | 1)),((lean_object*)(((size_t)(1) << 1) | 1))}};
static const lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__0 = (const lean_object*)&l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__0_value;
static const lean_array_object l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_array_object) + sizeof(void*)*0, .m_other = 0, .m_tag = 246}, .m_size = 0, .m_capacity = 0, .m_data = {}};
static const lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__1 = (const lean_object*)&l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__1_value;
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg(lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___boxed(lean_object*, lean_object*, lean_object*, lean_object*);
static const lean_ctor_object l_Signed_OrdinaryCells_compute___closed__0_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(1000000) << 1) | 1)),((lean_object*)(((size_t)(0) << 1) | 1))}};
static const lean_object* l_Signed_OrdinaryCells_compute___closed__0 = (const lean_object*)&l_Signed_OrdinaryCells_compute___closed__0_value;
static const lean_ctor_object l_Signed_OrdinaryCells_compute___closed__1_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_compute___closed__0_value)}};
static const lean_object* l_Signed_OrdinaryCells_compute___closed__1 = (const lean_object*)&l_Signed_OrdinaryCells_compute___closed__1_value;
static const lean_ctor_object l_Signed_OrdinaryCells_compute___closed__2_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_compute___closed__1_value)}};
static const lean_object* l_Signed_OrdinaryCells_compute___closed__2 = (const lean_object*)&l_Signed_OrdinaryCells_compute___closed__2_value;
static const lean_ctor_object l_Signed_OrdinaryCells_compute___closed__3_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_compute___closed__2_value)}};
static const lean_object* l_Signed_OrdinaryCells_compute___closed__3 = (const lean_object*)&l_Signed_OrdinaryCells_compute___closed__3_value;
static const lean_ctor_object l_Signed_OrdinaryCells_compute___closed__4_value = {.m_header = {.m_rc = 0, .m_cs_sz = sizeof(lean_ctor_object) + sizeof(void*)*2 + 0, .m_other = 2, .m_tag = 0}, .m_objs = {((lean_object*)(((size_t)(0) << 1) | 1)),((lean_object*)&l_Signed_OrdinaryCells_compute___closed__3_value)}};
static const lean_object* l_Signed_OrdinaryCells_compute___closed__4 = (const lean_object*)&l_Signed_OrdinaryCells_compute___closed__4_value;
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_compute(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_compute___boxed(lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___boxed(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static lean_once_cell_t l_Signed_OrdinaryCells_awarded___closed__0_once = LEAN_ONCE_CELL_INITIALIZER;
static lean_object* l_Signed_OrdinaryCells_awarded___closed__0;
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_awarded(lean_object*);
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_awarded___boxed(lean_object*);
static lean_object* _init_l_Signed_OrdinaryCells_cutoff___closed__0(void){
_start:
{
lean_object* v___x_1_; lean_object* v___x_2_; 
v___x_1_ = lean_unsigned_to_nat(10000u);
v___x_2_ = lean_nat_to_int(v___x_1_);
return v___x_2_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_cutoff___closed__1(void){
_start:
{
lean_object* v___x_3_; lean_object* v___x_4_; 
v___x_3_ = lean_unsigned_to_nat(0u);
v___x_4_ = lean_nat_to_int(v___x_3_);
return v___x_4_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_cutoff___closed__2(void){
_start:
{
lean_object* v___x_5_; lean_object* v___x_6_; 
v___x_5_ = lean_unsigned_to_nat(1u);
v___x_6_ = lean_nat_to_int(v___x_5_);
return v___x_6_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cutoff(lean_object* v_f_7_, lean_object* v_r_8_, lean_object* v_a_9_){
_start:
{
lean_object* v_c_10_; lean_object* v_r_11_; lean_object* v_a_12_; lean_object* v___y_14_; lean_object* v___y_15_; lean_object* v___y_16_; lean_object* v___x_20_; lean_object* v___x_21_; lean_object* v___x_22_; lean_object* v___x_23_; lean_object* v___y_25_; uint8_t v___x_32_; 
v_c_10_ = lean_ctor_get(v_f_7_, 0);
v_r_11_ = lean_ctor_get(v_f_7_, 1);
v_a_12_ = lean_ctor_get(v_f_7_, 2);
v___x_20_ = lean_obj_once(&l_Signed_OrdinaryCells_cutoff___closed__0, &l_Signed_OrdinaryCells_cutoff___closed__0_once, _init_l_Signed_OrdinaryCells_cutoff___closed__0);
v___x_21_ = lean_int_mul(v___x_20_, v_c_10_);
v___x_22_ = lean_nat_to_int(v_r_8_);
v___x_23_ = lean_obj_once(&l_Signed_OrdinaryCells_cutoff___closed__1, &l_Signed_OrdinaryCells_cutoff___closed__1_once, _init_l_Signed_OrdinaryCells_cutoff___closed__1);
v___x_32_ = lean_int_dec_lt(v_r_11_, v___x_23_);
if (v___x_32_ == 0)
{
v___y_25_ = v___x_23_;
goto v___jp_24_;
}
else
{
lean_object* v___x_33_; 
v___x_33_ = lean_obj_once(&l_Signed_OrdinaryCells_cutoff___closed__2, &l_Signed_OrdinaryCells_cutoff___closed__2_once, _init_l_Signed_OrdinaryCells_cutoff___closed__2);
v___y_25_ = v___x_33_;
goto v___jp_24_;
}
v___jp_13_:
{
lean_object* v___x_17_; lean_object* v___x_18_; lean_object* v___x_19_; 
v___x_17_ = lean_int_add(v___y_14_, v___y_16_);
lean_dec(v___y_14_);
v___x_18_ = lean_int_mul(v_a_12_, v___x_17_);
lean_dec(v___x_17_);
v___x_19_ = lean_int_add(v___y_15_, v___x_18_);
lean_dec(v___x_18_);
lean_dec(v___y_15_);
return v___x_19_;
}
v___jp_24_:
{
lean_object* v___x_26_; lean_object* v___x_27_; lean_object* v___x_28_; lean_object* v___x_29_; uint8_t v___x_30_; 
v___x_26_ = lean_int_add(v___x_22_, v___y_25_);
lean_dec(v___x_22_);
v___x_27_ = lean_int_mul(v_r_11_, v___x_26_);
lean_dec(v___x_26_);
v___x_28_ = lean_int_add(v___x_21_, v___x_27_);
lean_dec(v___x_27_);
lean_dec(v___x_21_);
v___x_29_ = lean_nat_to_int(v_a_9_);
v___x_30_ = lean_int_dec_lt(v_a_12_, v___x_23_);
if (v___x_30_ == 0)
{
v___y_14_ = v___x_29_;
v___y_15_ = v___x_28_;
v___y_16_ = v___x_23_;
goto v___jp_13_;
}
else
{
lean_object* v___x_31_; 
v___x_31_ = lean_obj_once(&l_Signed_OrdinaryCells_cutoff___closed__2, &l_Signed_OrdinaryCells_cutoff___closed__2_once, _init_l_Signed_OrdinaryCells_cutoff___closed__2);
v___y_14_ = v___x_29_;
v___y_15_ = v___x_28_;
v___y_16_ = v___x_31_;
goto v___jp_13_;
}
}
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cutoff___boxed(lean_object* v_f_34_, lean_object* v_r_35_, lean_object* v_a_36_){
_start:
{
lean_object* v_res_37_; 
v_res_37_ = l_Signed_OrdinaryCells_cutoff(v_f_34_, v_r_35_, v_a_36_);
lean_dec_ref(v_f_34_);
return v_res_37_;
}
}
LEAN_EXPORT lean_object* l_List_foldl___at___00Signed_OrdinaryCells_knot_spec__0(lean_object* v_r_38_, lean_object* v_a_39_, lean_object* v_x_40_, lean_object* v_x_41_){
_start:
{
if (lean_obj_tag(v_x_41_) == 0)
{
lean_dec(v_a_39_);
lean_dec(v_r_38_);
return v_x_40_;
}
else
{
lean_object* v_head_42_; lean_object* v_tail_43_; lean_object* v___x_44_; uint8_t v___x_45_; 
v_head_42_ = lean_ctor_get(v_x_41_, 0);
v_tail_43_ = lean_ctor_get(v_x_41_, 1);
lean_inc(v_a_39_);
lean_inc(v_r_38_);
v___x_44_ = l_Signed_OrdinaryCells_cutoff(v_head_42_, v_r_38_, v_a_39_);
v___x_45_ = lean_int_dec_le(v_x_40_, v___x_44_);
if (v___x_45_ == 0)
{
lean_dec(v___x_44_);
v_x_41_ = v_tail_43_;
goto _start;
}
else
{
lean_dec(v_x_40_);
v_x_40_ = v___x_44_;
v_x_41_ = v_tail_43_;
goto _start;
}
}
}
}
LEAN_EXPORT lean_object* l_List_foldl___at___00Signed_OrdinaryCells_knot_spec__0___boxed(lean_object* v_r_48_, lean_object* v_a_49_, lean_object* v_x_50_, lean_object* v_x_51_){
_start:
{
lean_object* v_res_52_; 
v_res_52_ = l_List_foldl___at___00Signed_OrdinaryCells_knot_spec__0(v_r_48_, v_a_49_, v_x_50_, v_x_51_);
lean_dec(v_x_51_);
return v_res_52_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_knot___closed__0(void){
_start:
{
lean_object* v___x_53_; lean_object* v___x_54_; 
v___x_53_ = lean_unsigned_to_nat(1414000u);
v___x_54_ = lean_nat_to_int(v___x_53_);
return v___x_54_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_knot___closed__1(void){
_start:
{
lean_object* v___x_55_; lean_object* v___x_56_; 
v___x_55_ = lean_cstr_to_nat("4360000000");
v___x_56_ = lean_nat_to_int(v___x_55_);
return v___x_56_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_knot(lean_object* v_r_57_, lean_object* v_a_58_, lean_object* v_forms_59_){
_start:
{
lean_object* v___y_61_; lean_object* v___x_66_; lean_object* v___x_67_; lean_object* v___x_68_; lean_object* v___x_69_; lean_object* v___x_70_; lean_object* v___x_71_; uint8_t v___x_72_; 
v___x_66_ = lean_obj_once(&l_Signed_OrdinaryCells_cutoff___closed__1, &l_Signed_OrdinaryCells_cutoff___closed__1_once, _init_l_Signed_OrdinaryCells_cutoff___closed__1);
v___x_67_ = lean_obj_once(&l_Signed_OrdinaryCells_knot___closed__0, &l_Signed_OrdinaryCells_knot___closed__0_once, _init_l_Signed_OrdinaryCells_knot___closed__0);
lean_inc(v_a_58_);
v___x_68_ = lean_nat_to_int(v_a_58_);
v___x_69_ = lean_int_mul(v___x_67_, v___x_68_);
lean_dec(v___x_68_);
v___x_70_ = lean_obj_once(&l_Signed_OrdinaryCells_knot___closed__1, &l_Signed_OrdinaryCells_knot___closed__1_once, _init_l_Signed_OrdinaryCells_knot___closed__1);
v___x_71_ = lean_int_sub(v___x_69_, v___x_70_);
lean_dec(v___x_69_);
v___x_72_ = lean_int_dec_le(v___x_66_, v___x_71_);
if (v___x_72_ == 0)
{
lean_dec(v___x_71_);
v___y_61_ = v___x_66_;
goto v___jp_60_;
}
else
{
v___y_61_ = v___x_71_;
goto v___jp_60_;
}
v___jp_60_:
{
lean_object* v___x_62_; lean_object* v___x_63_; lean_object* v___x_64_; lean_object* v___x_65_; 
v___x_62_ = l_List_foldl___at___00Signed_OrdinaryCells_knot_spec__0(v_r_57_, v_a_58_, v___y_61_, v_forms_59_);
v___x_63_ = l_Int_toNat(v___x_62_);
lean_dec(v___x_62_);
v___x_64_ = lean_unsigned_to_nat(10000u);
v___x_65_ = lean_nat_div(v___x_63_, v___x_64_);
lean_dec(v___x_63_);
return v___x_65_;
}
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_knot___boxed(lean_object* v_r_73_, lean_object* v_a_74_, lean_object* v_forms_75_){
_start:
{
lean_object* v_res_76_; 
v_res_76_ = l_Signed_OrdinaryCells_knot(v_r_73_, v_a_74_, v_forms_75_);
lean_dec(v_forms_75_);
return v_res_76_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_endpoint(lean_object* v_v_77_, lean_object* v_l_78_, lean_object* v_r_79_, lean_object* v_p_80_, lean_object* v_q_81_){
_start:
{
lean_object* v___x_82_; lean_object* v___x_83_; lean_object* v___x_84_; uint8_t v___x_85_; 
v___x_82_ = lean_unsigned_to_nat(2u);
v___x_83_ = lean_nat_mul(v___x_82_, v_p_80_);
v___x_84_ = lean_nat_add(v_l_78_, v___x_83_);
v___x_85_ = lean_nat_dec_le(v_v_77_, v___x_84_);
lean_dec(v___x_84_);
if (v___x_85_ == 0)
{
lean_object* v___x_86_; lean_object* v___x_87_; uint8_t v___x_88_; 
v___x_86_ = lean_nat_mul(v___x_82_, v_q_81_);
v___x_87_ = lean_nat_add(v_r_79_, v___x_86_);
v___x_88_ = lean_nat_dec_le(v_v_77_, v___x_87_);
if (v___x_88_ == 0)
{
lean_object* v___x_89_; 
lean_dec(v___x_87_);
lean_dec(v___x_86_);
lean_dec(v___x_83_);
v___x_89_ = lean_unsigned_to_nat(0u);
return v___x_89_;
}
else
{
uint8_t v___x_90_; 
v___x_90_ = lean_nat_dec_lt(v_r_79_, v_l_78_);
if (v___x_90_ == 0)
{
lean_object* v___x_91_; 
lean_dec(v___x_87_);
lean_dec(v___x_86_);
lean_dec(v___x_83_);
v___x_91_ = lean_unsigned_to_nat(0u);
return v___x_91_;
}
else
{
lean_object* v___x_92_; lean_object* v___x_93_; lean_object* v_rise_94_; lean_object* v___x_95_; uint8_t v___x_96_; 
v___x_92_ = lean_nat_add(v___x_86_, v_r_79_);
lean_dec(v___x_86_);
v___x_93_ = lean_nat_add(v___x_83_, v_l_78_);
v_rise_94_ = lean_nat_sub(v___x_92_, v___x_93_);
lean_dec(v___x_93_);
lean_dec(v___x_92_);
v___x_95_ = lean_unsigned_to_nat(0u);
v___x_96_ = lean_nat_dec_lt(v___x_95_, v_rise_94_);
if (v___x_96_ == 0)
{
lean_dec(v_rise_94_);
lean_dec(v___x_87_);
lean_dec(v___x_83_);
return v___x_95_;
}
else
{
lean_object* v___x_97_; lean_object* v___x_98_; lean_object* v___x_99_; lean_object* v___x_100_; lean_object* v___x_101_; lean_object* v___x_102_; lean_object* v___x_103_; 
v___x_97_ = lean_nat_sub(v___x_87_, v_v_77_);
lean_dec(v___x_87_);
v___x_98_ = lean_nat_mul(v_l_78_, v___x_97_);
lean_dec(v___x_97_);
v___x_99_ = lean_nat_sub(v_v_77_, v_l_78_);
v___x_100_ = lean_nat_sub(v___x_99_, v___x_83_);
lean_dec(v___x_83_);
lean_dec(v___x_99_);
v___x_101_ = lean_nat_mul(v_r_79_, v___x_100_);
lean_dec(v___x_100_);
v___x_102_ = lean_nat_add(v___x_98_, v___x_101_);
lean_dec(v___x_101_);
lean_dec(v___x_98_);
v___x_103_ = lean_nat_div(v___x_102_, v_rise_94_);
lean_dec(v_rise_94_);
lean_dec(v___x_102_);
return v___x_103_;
}
}
}
}
else
{
lean_dec(v___x_83_);
lean_inc(v_l_78_);
return v_l_78_;
}
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_endpoint___boxed(lean_object* v_v_104_, lean_object* v_l_105_, lean_object* v_r_106_, lean_object* v_p_107_, lean_object* v_q_108_){
_start:
{
lean_object* v_res_109_; 
v_res_109_ = l_Signed_OrdinaryCells_endpoint(v_v_104_, v_l_105_, v_r_106_, v_p_107_, v_q_108_);
lean_dec(v_q_108_);
lean_dec(v_p_107_);
lean_dec(v_r_106_);
lean_dec(v_l_105_);
lean_dec(v_v_104_);
return v_res_109_;
}
}
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___redArg(lean_object* v_r_110_, lean_object* v_a_111_, lean_object* v_v_112_, lean_object* v_as_x27_113_, lean_object* v_b_114_){
_start:
{
if (lean_obj_tag(v_as_x27_113_) == 0)
{
lean_dec(v_a_111_);
lean_dec(v_r_110_);
return v_b_114_;
}
else
{
lean_object* v_head_115_; lean_object* v_snd_116_; lean_object* v_snd_117_; lean_object* v_snd_118_; lean_object* v_tail_119_; lean_object* v_fst_120_; lean_object* v_snd_121_; lean_object* v_fst_122_; lean_object* v___x_124_; uint8_t v_isShared_125_; uint8_t v_isSharedCheck_177_; 
v_head_115_ = lean_ctor_get(v_as_x27_113_, 0);
v_snd_116_ = lean_ctor_get(v_b_114_, 1);
lean_inc(v_snd_116_);
v_snd_117_ = lean_ctor_get(v_snd_116_, 1);
lean_inc(v_snd_117_);
v_snd_118_ = lean_ctor_get(v_snd_117_, 1);
lean_inc(v_snd_118_);
v_tail_119_ = lean_ctor_get(v_as_x27_113_, 1);
v_fst_120_ = lean_ctor_get(v_head_115_, 0);
v_snd_121_ = lean_ctor_get(v_head_115_, 1);
v_fst_122_ = lean_ctor_get(v_b_114_, 0);
v_isSharedCheck_177_ = !lean_is_exclusive(v_b_114_);
if (v_isSharedCheck_177_ == 0)
{
lean_object* v_unused_178_; 
v_unused_178_ = lean_ctor_get(v_b_114_, 1);
lean_dec(v_unused_178_);
v___x_124_ = v_b_114_;
v_isShared_125_ = v_isSharedCheck_177_;
goto v_resetjp_123_;
}
else
{
lean_inc(v_fst_122_);
lean_dec(v_b_114_);
v___x_124_ = lean_box(0);
v_isShared_125_ = v_isSharedCheck_177_;
goto v_resetjp_123_;
}
v_resetjp_123_:
{
lean_object* v_fst_126_; lean_object* v___x_128_; uint8_t v_isShared_129_; uint8_t v_isSharedCheck_175_; 
v_fst_126_ = lean_ctor_get(v_snd_116_, 0);
v_isSharedCheck_175_ = !lean_is_exclusive(v_snd_116_);
if (v_isSharedCheck_175_ == 0)
{
lean_object* v_unused_176_; 
v_unused_176_ = lean_ctor_get(v_snd_116_, 1);
lean_dec(v_unused_176_);
v___x_128_ = v_snd_116_;
v_isShared_129_ = v_isSharedCheck_175_;
goto v_resetjp_127_;
}
else
{
lean_inc(v_fst_126_);
lean_dec(v_snd_116_);
v___x_128_ = lean_box(0);
v_isShared_129_ = v_isSharedCheck_175_;
goto v_resetjp_127_;
}
v_resetjp_127_:
{
lean_object* v_fst_130_; lean_object* v___x_132_; uint8_t v_isShared_133_; uint8_t v_isSharedCheck_173_; 
v_fst_130_ = lean_ctor_get(v_snd_117_, 0);
v_isSharedCheck_173_ = !lean_is_exclusive(v_snd_117_);
if (v_isSharedCheck_173_ == 0)
{
lean_object* v_unused_174_; 
v_unused_174_ = lean_ctor_get(v_snd_117_, 1);
lean_dec(v_unused_174_);
v___x_132_ = v_snd_117_;
v_isShared_133_ = v_isSharedCheck_173_;
goto v_resetjp_131_;
}
else
{
lean_inc(v_fst_130_);
lean_dec(v_snd_117_);
v___x_132_ = lean_box(0);
v_isShared_133_ = v_isSharedCheck_173_;
goto v_resetjp_131_;
}
v_resetjp_131_:
{
lean_object* v_fst_134_; lean_object* v_snd_135_; lean_object* v___x_137_; uint8_t v_isShared_138_; uint8_t v_isSharedCheck_172_; 
v_fst_134_ = lean_ctor_get(v_snd_118_, 0);
v_snd_135_ = lean_ctor_get(v_snd_118_, 1);
v_isSharedCheck_172_ = !lean_is_exclusive(v_snd_118_);
if (v_isSharedCheck_172_ == 0)
{
v___x_137_ = v_snd_118_;
v_isShared_138_ = v_isSharedCheck_172_;
goto v_resetjp_136_;
}
else
{
lean_inc(v_snd_135_);
lean_inc(v_fst_134_);
lean_dec(v_snd_118_);
v___x_137_ = lean_box(0);
v_isShared_138_ = v_isSharedCheck_172_;
goto v_resetjp_136_;
}
v_resetjp_136_:
{
lean_object* v_best_139_; lean_object* v___x_140_; lean_object* v_best_142_; lean_object* v_left_143_; lean_object* v_slack_144_; lean_object* v___y_159_; uint8_t v___x_164_; 
v_best_139_ = lean_unsigned_to_nat(0u);
lean_inc(v_a_111_);
lean_inc(v_r_110_);
v___x_140_ = l_Signed_OrdinaryCells_knot(v_r_110_, v_a_111_, v_snd_121_);
v___x_164_ = lean_nat_dec_eq(v_fst_120_, v_best_139_);
if (v___x_164_ == 0)
{
lean_object* v___x_165_; lean_object* v___x_166_; lean_object* v___x_167_; lean_object* v___x_168_; lean_object* v___x_169_; lean_object* v___x_170_; uint8_t v___x_171_; 
v___x_165_ = lean_unsigned_to_nat(2u);
v___x_166_ = lean_nat_mul(v___x_165_, v_fst_120_);
v___x_167_ = lean_nat_add(v___x_166_, v___x_140_);
lean_dec(v___x_166_);
v___x_168_ = lean_nat_mul(v___x_165_, v_fst_134_);
v___x_169_ = lean_nat_add(v___x_168_, v_fst_130_);
lean_dec(v___x_168_);
v___x_170_ = lean_nat_sub(v___x_167_, v___x_169_);
lean_dec(v___x_169_);
lean_dec(v___x_167_);
v___x_171_ = lean_nat_dec_le(v_snd_135_, v___x_170_);
if (v___x_171_ == 0)
{
lean_dec(v_snd_135_);
v___y_159_ = v___x_170_;
goto v___jp_158_;
}
else
{
lean_dec(v___x_170_);
v___y_159_ = v_snd_135_;
goto v___jp_158_;
}
}
else
{
lean_dec(v_fst_134_);
lean_dec(v_fst_130_);
lean_dec(v_fst_126_);
lean_inc(v___x_140_);
v_best_142_ = v_fst_122_;
v_left_143_ = v___x_140_;
v_slack_144_ = v_snd_135_;
goto v___jp_141_;
}
v___jp_141_:
{
lean_object* v___x_146_; 
lean_inc(v_fst_120_);
if (v_isShared_138_ == 0)
{
lean_ctor_set(v___x_137_, 1, v_slack_144_);
lean_ctor_set(v___x_137_, 0, v_fst_120_);
v___x_146_ = v___x_137_;
goto v_reusejp_145_;
}
else
{
lean_object* v_reuseFailAlloc_157_; 
v_reuseFailAlloc_157_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_157_, 0, v_fst_120_);
lean_ctor_set(v_reuseFailAlloc_157_, 1, v_slack_144_);
v___x_146_ = v_reuseFailAlloc_157_;
goto v_reusejp_145_;
}
v_reusejp_145_:
{
lean_object* v___x_148_; 
if (v_isShared_133_ == 0)
{
lean_ctor_set(v___x_132_, 1, v___x_146_);
lean_ctor_set(v___x_132_, 0, v___x_140_);
v___x_148_ = v___x_132_;
goto v_reusejp_147_;
}
else
{
lean_object* v_reuseFailAlloc_156_; 
v_reuseFailAlloc_156_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_156_, 0, v___x_140_);
lean_ctor_set(v_reuseFailAlloc_156_, 1, v___x_146_);
v___x_148_ = v_reuseFailAlloc_156_;
goto v_reusejp_147_;
}
v_reusejp_147_:
{
lean_object* v___x_150_; 
if (v_isShared_129_ == 0)
{
lean_ctor_set(v___x_128_, 1, v___x_148_);
lean_ctor_set(v___x_128_, 0, v_left_143_);
v___x_150_ = v___x_128_;
goto v_reusejp_149_;
}
else
{
lean_object* v_reuseFailAlloc_155_; 
v_reuseFailAlloc_155_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_155_, 0, v_left_143_);
lean_ctor_set(v_reuseFailAlloc_155_, 1, v___x_148_);
v___x_150_ = v_reuseFailAlloc_155_;
goto v_reusejp_149_;
}
v_reusejp_149_:
{
lean_object* v___x_152_; 
if (v_isShared_125_ == 0)
{
lean_ctor_set(v___x_124_, 1, v___x_150_);
lean_ctor_set(v___x_124_, 0, v_best_142_);
v___x_152_ = v___x_124_;
goto v_reusejp_151_;
}
else
{
lean_object* v_reuseFailAlloc_154_; 
v_reuseFailAlloc_154_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_154_, 0, v_best_142_);
lean_ctor_set(v_reuseFailAlloc_154_, 1, v___x_150_);
v___x_152_ = v_reuseFailAlloc_154_;
goto v_reusejp_151_;
}
v_reusejp_151_:
{
v_as_x27_113_ = v_tail_119_;
v_b_114_ = v___x_152_;
goto _start;
}
}
}
}
}
v___jp_158_:
{
lean_object* v___x_160_; lean_object* v___x_161_; lean_object* v___x_162_; uint8_t v___x_163_; 
v___x_160_ = lean_unsigned_to_nat(3u);
v___x_161_ = lean_nat_add(v_v_112_, v___x_160_);
v___x_162_ = l_Signed_OrdinaryCells_endpoint(v___x_161_, v_fst_130_, v___x_140_, v_fst_134_, v_fst_120_);
lean_dec(v_fst_134_);
lean_dec(v_fst_130_);
lean_dec(v___x_161_);
v___x_163_ = lean_nat_dec_le(v_fst_122_, v___x_162_);
if (v___x_163_ == 0)
{
lean_dec(v___x_162_);
v_best_142_ = v_fst_122_;
v_left_143_ = v_fst_126_;
v_slack_144_ = v___y_159_;
goto v___jp_141_;
}
else
{
lean_dec(v_fst_122_);
v_best_142_ = v___x_162_;
v_left_143_ = v_fst_126_;
v_slack_144_ = v___y_159_;
goto v___jp_141_;
}
}
}
}
}
}
}
}
}
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___redArg___boxed(lean_object* v_r_179_, lean_object* v_a_180_, lean_object* v_v_181_, lean_object* v_as_x27_182_, lean_object* v_b_183_){
_start:
{
lean_object* v_res_184_; 
v_res_184_ = l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___redArg(v_r_179_, v_a_180_, v_v_181_, v_as_x27_182_, v_b_183_);
lean_dec(v_as_x27_182_);
lean_dec(v_v_181_);
return v_res_184_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_tops(lean_object* v_a_197_, lean_object* v_r_198_, lean_object* v_v_199_){
_start:
{
lean_object* v___x_200_; lean_object* v___x_201_; lean_object* v___x_202_; lean_object* v_snd_203_; lean_object* v_snd_204_; lean_object* v_snd_205_; lean_object* v_fst_206_; lean_object* v_fst_207_; lean_object* v_fst_208_; lean_object* v___x_210_; uint8_t v_isShared_211_; uint8_t v_isSharedCheck_239_; 
v___x_200_ = l_Signed_OrdinaryCells_charts;
v___x_201_ = ((lean_object*)(l_Signed_OrdinaryCells_tops___closed__3));
v___x_202_ = l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___redArg(v_r_198_, v_a_197_, v_v_199_, v___x_200_, v___x_201_);
v_snd_203_ = lean_ctor_get(v___x_202_, 1);
lean_inc(v_snd_203_);
v_snd_204_ = lean_ctor_get(v_snd_203_, 1);
lean_inc(v_snd_204_);
v_snd_205_ = lean_ctor_get(v_snd_204_, 1);
lean_inc(v_snd_205_);
v_fst_206_ = lean_ctor_get(v___x_202_, 0);
lean_inc(v_fst_206_);
lean_dec_ref(v___x_202_);
v_fst_207_ = lean_ctor_get(v_snd_203_, 0);
lean_inc(v_fst_207_);
lean_dec(v_snd_203_);
v_fst_208_ = lean_ctor_get(v_snd_204_, 0);
v_isSharedCheck_239_ = !lean_is_exclusive(v_snd_204_);
if (v_isSharedCheck_239_ == 0)
{
lean_object* v_unused_240_; 
v_unused_240_ = lean_ctor_get(v_snd_204_, 1);
lean_dec(v_unused_240_);
v___x_210_ = v_snd_204_;
v_isShared_211_ = v_isSharedCheck_239_;
goto v_resetjp_209_;
}
else
{
lean_inc(v_fst_208_);
lean_dec(v_snd_204_);
v___x_210_ = lean_box(0);
v_isShared_211_ = v_isSharedCheck_239_;
goto v_resetjp_209_;
}
v_resetjp_209_:
{
lean_object* v_fst_212_; lean_object* v_snd_213_; lean_object* v___x_215_; uint8_t v_isShared_216_; uint8_t v_isSharedCheck_238_; 
v_fst_212_ = lean_ctor_get(v_snd_205_, 0);
v_snd_213_ = lean_ctor_get(v_snd_205_, 1);
v_isSharedCheck_238_ = !lean_is_exclusive(v_snd_205_);
if (v_isSharedCheck_238_ == 0)
{
v___x_215_ = v_snd_205_;
v_isShared_216_ = v_isSharedCheck_238_;
goto v_resetjp_214_;
}
else
{
lean_inc(v_snd_213_);
lean_inc(v_fst_212_);
lean_dec(v_snd_205_);
v___x_215_ = lean_box(0);
v_isShared_216_ = v_isSharedCheck_238_;
goto v_resetjp_214_;
}
v_resetjp_214_:
{
lean_object* v_best_218_; lean_object* v___x_231_; lean_object* v___x_232_; lean_object* v___x_233_; lean_object* v___x_234_; lean_object* v___x_235_; uint8_t v___x_236_; 
v___x_231_ = lean_unsigned_to_nat(3u);
v___x_232_ = lean_nat_add(v_v_199_, v___x_231_);
v___x_233_ = lean_unsigned_to_nat(2u);
v___x_234_ = lean_nat_mul(v___x_233_, v_fst_212_);
lean_dec(v_fst_212_);
v___x_235_ = lean_nat_add(v_fst_208_, v___x_234_);
lean_dec(v___x_234_);
v___x_236_ = lean_nat_dec_le(v___x_232_, v___x_235_);
lean_dec(v___x_235_);
lean_dec(v___x_232_);
if (v___x_236_ == 0)
{
lean_dec(v_fst_208_);
v_best_218_ = v_fst_206_;
goto v___jp_217_;
}
else
{
uint8_t v___x_237_; 
v___x_237_ = lean_nat_dec_le(v_fst_206_, v_fst_208_);
if (v___x_237_ == 0)
{
lean_dec(v_fst_208_);
v_best_218_ = v_fst_206_;
goto v___jp_217_;
}
else
{
lean_dec(v_fst_206_);
v_best_218_ = v_fst_208_;
goto v___jp_217_;
}
}
v___jp_217_:
{
lean_object* v___x_219_; lean_object* v___x_220_; lean_object* v___x_221_; lean_object* v___x_222_; lean_object* v___x_223_; lean_object* v___x_224_; lean_object* v___x_226_; 
v___x_219_ = lean_unsigned_to_nat(1u);
v___x_220_ = lean_nat_sub(v_best_218_, v___x_219_);
lean_dec(v_best_218_);
v___x_221_ = lean_unsigned_to_nat(100u);
v___x_222_ = lean_nat_div(v___x_220_, v___x_221_);
lean_dec(v___x_220_);
v___x_223_ = lean_nat_sub(v_fst_207_, v___x_219_);
lean_dec(v_fst_207_);
v___x_224_ = lean_nat_div(v___x_223_, v___x_221_);
lean_dec(v___x_223_);
if (v_isShared_216_ == 0)
{
lean_ctor_set(v___x_215_, 0, v___x_224_);
v___x_226_ = v___x_215_;
goto v_reusejp_225_;
}
else
{
lean_object* v_reuseFailAlloc_230_; 
v_reuseFailAlloc_230_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_230_, 0, v___x_224_);
lean_ctor_set(v_reuseFailAlloc_230_, 1, v_snd_213_);
v___x_226_ = v_reuseFailAlloc_230_;
goto v_reusejp_225_;
}
v_reusejp_225_:
{
lean_object* v___x_228_; 
if (v_isShared_211_ == 0)
{
lean_ctor_set(v___x_210_, 1, v___x_226_);
lean_ctor_set(v___x_210_, 0, v___x_222_);
v___x_228_ = v___x_210_;
goto v_reusejp_227_;
}
else
{
lean_object* v_reuseFailAlloc_229_; 
v_reuseFailAlloc_229_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_229_, 0, v___x_222_);
lean_ctor_set(v_reuseFailAlloc_229_, 1, v___x_226_);
v___x_228_ = v_reuseFailAlloc_229_;
goto v_reusejp_227_;
}
v_reusejp_227_:
{
return v___x_228_;
}
}
}
}
}
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_tops___boxed(lean_object* v_a_241_, lean_object* v_r_242_, lean_object* v_v_243_){
_start:
{
lean_object* v_res_244_; 
v_res_244_ = l_Signed_OrdinaryCells_tops(v_a_241_, v_r_242_, v_v_243_);
lean_dec(v_v_243_);
return v_res_244_;
}
}
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0(lean_object* v_r_245_, lean_object* v_a_246_, lean_object* v_v_247_, lean_object* v_as_248_, lean_object* v_as_x27_249_, lean_object* v_b_250_, lean_object* v_a_251_){
_start:
{
lean_object* v___x_252_; 
v___x_252_ = l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___redArg(v_r_245_, v_a_246_, v_v_247_, v_as_x27_249_, v_b_250_);
return v___x_252_;
}
}
LEAN_EXPORT lean_object* l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0___boxed(lean_object* v_r_253_, lean_object* v_a_254_, lean_object* v_v_255_, lean_object* v_as_256_, lean_object* v_as_x27_257_, lean_object* v_b_258_, lean_object* v_a_259_){
_start:
{
lean_object* v_res_260_; 
v_res_260_ = l_List_forIn_x27_loop___at___00Signed_OrdinaryCells_tops_spec__0(v_r_253_, v_a_254_, v_v_255_, v_as_256_, v_as_x27_257_, v_b_258_, v_a_259_);
lean_dec(v_as_x27_257_);
lean_dec(v_as_256_);
lean_dec(v_v_255_);
return v_res_260_;
}
}
LEAN_EXPORT uint8_t l_List_any___at___00Signed_OrdinaryCells_admits_spec__0(lean_object* v_r_334_, lean_object* v_h_335_, lean_object* v_x_336_){
_start:
{
if (lean_obj_tag(v_x_336_) == 0)
{
uint8_t v___x_337_; 
v___x_337_ = 0;
return v___x_337_;
}
else
{
lean_object* v_head_338_; lean_object* v_tail_339_; lean_object* v_fst_340_; lean_object* v_snd_341_; lean_object* v___x_342_; lean_object* v___x_343_; lean_object* v___x_344_; lean_object* v___x_345_; lean_object* v___x_346_; lean_object* v___x_347_; lean_object* v___x_348_; lean_object* v___x_349_; lean_object* v___x_350_; lean_object* v___x_351_; lean_object* v___x_352_; lean_object* v___x_353_; lean_object* v___x_354_; uint8_t v___x_355_; 
v_head_338_ = lean_ctor_get(v_x_336_, 0);
v_tail_339_ = lean_ctor_get(v_x_336_, 1);
v_fst_340_ = lean_ctor_get(v_head_338_, 0);
v_snd_341_ = lean_ctor_get(v_head_338_, 1);
v___x_342_ = lean_unsigned_to_nat(10000000u);
v___x_343_ = lean_unsigned_to_nat(10000u);
v___x_344_ = lean_nat_mul(v___x_343_, v_fst_340_);
v___x_345_ = lean_unsigned_to_nat(1000u);
v___x_346_ = lean_nat_mul(v___x_345_, v_r_334_);
v___x_347_ = lean_nat_sub(v___x_344_, v___x_346_);
v___x_348_ = lean_unsigned_to_nat(2u);
v___x_349_ = lean_nat_mul(v___x_348_, v_r_334_);
v___x_350_ = lean_nat_mul(v___x_349_, v_snd_341_);
lean_dec(v___x_349_);
v___x_351_ = lean_nat_add(v___x_347_, v___x_350_);
lean_dec(v___x_350_);
lean_dec(v___x_347_);
v___x_352_ = lean_nat_mul(v___x_342_, v___x_351_);
lean_dec(v___x_351_);
v___x_353_ = lean_nat_add(v___x_344_, v___x_346_);
lean_dec(v___x_346_);
lean_dec(v___x_344_);
v___x_354_ = lean_nat_mul(v_h_335_, v___x_353_);
lean_dec(v___x_353_);
v___x_355_ = lean_nat_dec_le(v___x_352_, v___x_354_);
lean_dec(v___x_354_);
lean_dec(v___x_352_);
if (v___x_355_ == 0)
{
v_x_336_ = v_tail_339_;
goto _start;
}
else
{
return v___x_355_;
}
}
}
}
LEAN_EXPORT lean_object* l_List_any___at___00Signed_OrdinaryCells_admits_spec__0___boxed(lean_object* v_r_357_, lean_object* v_h_358_, lean_object* v_x_359_){
_start:
{
uint8_t v_res_360_; lean_object* v_r_361_; 
v_res_360_ = l_List_any___at___00Signed_OrdinaryCells_admits_spec__0(v_r_357_, v_h_358_, v_x_359_);
lean_dec(v_x_359_);
lean_dec(v_h_358_);
lean_dec(v_r_357_);
v_r_361_ = lean_box(v_res_360_);
return v_r_361_;
}
}
LEAN_EXPORT uint8_t l_Signed_OrdinaryCells_admits(lean_object* v_h_362_, lean_object* v_r_363_){
_start:
{
lean_object* v___x_364_; uint8_t v___x_365_; 
v___x_364_ = ((lean_object*)(l_Signed_OrdinaryCells_widths));
v___x_365_ = l_List_any___at___00Signed_OrdinaryCells_admits_spec__0(v_r_363_, v_h_362_, v___x_364_);
return v___x_365_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_admits___boxed(lean_object* v_h_366_, lean_object* v_r_367_){
_start:
{
uint8_t v_res_368_; lean_object* v_r_369_; 
v_res_368_ = l_Signed_OrdinaryCells_admits(v_h_366_, v_r_367_);
lean_dec(v_r_367_);
lean_dec(v_h_366_);
v_r_369_ = lean_box(v_res_368_);
return v_r_369_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell___lam__0(lean_object* v_u_370_, lean_object* v_k_371_, lean_object* v___x_372_, lean_object* v_z_373_){
_start:
{
lean_object* v___y_375_; lean_object* v___y_376_; lean_object* v___x_379_; lean_object* v___x_380_; lean_object* v___y_382_; lean_object* v___x_389_; uint8_t v___x_390_; 
v___x_379_ = lean_unsigned_to_nat(20u);
v___x_380_ = lean_nat_sub(v___x_379_, v_u_370_);
v___x_389_ = lean_array_get_size(v_z_373_);
v___x_390_ = lean_nat_dec_lt(v_k_371_, v___x_389_);
if (v___x_390_ == 0)
{
lean_object* v___x_391_; 
v___x_391_ = lean_unsigned_to_nat(0u);
v___y_382_ = v___x_391_;
goto v___jp_381_;
}
else
{
lean_object* v___x_392_; 
v___x_392_ = lean_array_fget_borrowed(v_z_373_, v_k_371_);
v___y_382_ = v___x_392_;
goto v___jp_381_;
}
v___jp_374_:
{
lean_object* v___x_377_; lean_object* v___x_378_; 
v___x_377_ = lean_nat_mul(v_u_370_, v___y_376_);
v___x_378_ = lean_nat_add(v___y_375_, v___x_377_);
lean_dec(v___x_377_);
lean_dec(v___y_375_);
return v___x_378_;
}
v___jp_381_:
{
lean_object* v___x_383_; lean_object* v___x_384_; lean_object* v___x_385_; uint8_t v___x_386_; 
v___x_383_ = lean_nat_mul(v___x_380_, v___y_382_);
lean_dec(v___x_380_);
v___x_384_ = lean_nat_add(v_k_371_, v___x_372_);
v___x_385_ = lean_array_get_size(v_z_373_);
v___x_386_ = lean_nat_dec_lt(v___x_384_, v___x_385_);
if (v___x_386_ == 0)
{
lean_object* v___x_387_; 
lean_dec(v___x_384_);
v___x_387_ = lean_unsigned_to_nat(0u);
v___y_375_ = v___x_383_;
v___y_376_ = v___x_387_;
goto v___jp_374_;
}
else
{
lean_object* v___x_388_; 
v___x_388_ = lean_array_fget_borrowed(v_z_373_, v___x_384_);
lean_dec(v___x_384_);
v___y_375_ = v___x_383_;
v___y_376_ = v___x_388_;
goto v___jp_374_;
}
}
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell___lam__0___boxed(lean_object* v_u_393_, lean_object* v_k_394_, lean_object* v___x_395_, lean_object* v_z_396_){
_start:
{
lean_object* v_res_397_; 
v_res_397_ = l_Signed_OrdinaryCells_cell___lam__0(v_u_393_, v_k_394_, v___x_395_, v_z_396_);
lean_dec_ref(v_z_396_);
lean_dec(v___x_395_);
lean_dec(v_k_394_);
lean_dec(v_u_393_);
return v_res_397_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell(lean_object* v_x_398_, lean_object* v_y_399_, lean_object* v_a_400_, lean_object* v_i_401_){
_start:
{
lean_object* v___x_402_; lean_object* v___x_403_; lean_object* v___x_404_; lean_object* v___x_405_; lean_object* v___x_406_; lean_object* v_t_407_; lean_object* v___x_408_; lean_object* v___x_409_; lean_object* v___x_410_; lean_object* v_u_411_; lean_object* v_k_412_; lean_object* v___x_413_; lean_object* v___x_414_; lean_object* v___x_415_; lean_object* v___x_416_; lean_object* v___x_417_; lean_object* v___x_418_; lean_object* v___x_419_; 
v___x_402_ = lean_unsigned_to_nat(2u);
v___x_403_ = lean_unsigned_to_nat(100u);
v___x_404_ = lean_nat_mod(v_a_400_, v___x_403_);
v___x_405_ = lean_nat_mul(v___x_402_, v___x_404_);
lean_dec(v___x_404_);
v___x_406_ = lean_unsigned_to_nat(1u);
v_t_407_ = lean_nat_add(v___x_405_, v___x_406_);
lean_dec(v___x_405_);
v___x_408_ = lean_unsigned_to_nat(10u);
v___x_409_ = lean_nat_mod(v_i_401_, v___x_408_);
v___x_410_ = lean_nat_mul(v___x_402_, v___x_409_);
lean_dec(v___x_409_);
v_u_411_ = lean_nat_add(v___x_410_, v___x_406_);
lean_dec(v___x_410_);
v_k_412_ = lean_nat_div(v_i_401_, v___x_408_);
v___x_413_ = lean_unsigned_to_nat(200u);
v___x_414_ = lean_nat_sub(v___x_413_, v_t_407_);
v___x_415_ = l_Signed_OrdinaryCells_cell___lam__0(v_u_411_, v_k_412_, v___x_406_, v_x_398_);
v___x_416_ = lean_nat_mul(v___x_414_, v___x_415_);
lean_dec(v___x_415_);
lean_dec(v___x_414_);
v___x_417_ = l_Signed_OrdinaryCells_cell___lam__0(v_u_411_, v_k_412_, v___x_406_, v_y_399_);
lean_dec(v_k_412_);
lean_dec(v_u_411_);
v___x_418_ = lean_nat_mul(v_t_407_, v___x_417_);
lean_dec(v___x_417_);
lean_dec(v_t_407_);
v___x_419_ = lean_nat_add(v___x_416_, v___x_418_);
lean_dec(v___x_418_);
lean_dec(v___x_416_);
return v___x_419_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_cell___boxed(lean_object* v_x_420_, lean_object* v_y_421_, lean_object* v_a_422_, lean_object* v_i_423_){
_start:
{
lean_object* v_res_424_; 
v_res_424_ = l_Signed_OrdinaryCells_cell(v_x_420_, v_y_421_, v_a_422_, v_i_423_);
lean_dec(v_i_423_);
lean_dec(v_a_422_);
lean_dec_ref(v_y_421_);
lean_dec_ref(v_x_420_);
return v_res_424_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___redArg(lean_object* v_x_425_, lean_object* v_y_426_, lean_object* v_a_427_, lean_object* v_range_428_, lean_object* v_b_429_, lean_object* v_i_430_){
_start:
{
lean_object* v_stop_431_; lean_object* v_step_432_; uint8_t v___x_433_; 
v_stop_431_ = lean_ctor_get(v_range_428_, 1);
v_step_432_ = lean_ctor_get(v_range_428_, 2);
v___x_433_ = lean_nat_dec_lt(v_i_430_, v_stop_431_);
if (v___x_433_ == 0)
{
lean_dec(v_i_430_);
return v_b_429_;
}
else
{
lean_object* v_fst_434_; lean_object* v_snd_435_; lean_object* v___x_437_; uint8_t v_isShared_438_; uint8_t v_isSharedCheck_447_; 
v_fst_434_ = lean_ctor_get(v_b_429_, 0);
v_snd_435_ = lean_ctor_get(v_b_429_, 1);
v_isSharedCheck_447_ = !lean_is_exclusive(v_b_429_);
if (v_isSharedCheck_447_ == 0)
{
v___x_437_ = v_b_429_;
v_isShared_438_ = v_isSharedCheck_447_;
goto v_resetjp_436_;
}
else
{
lean_inc(v_snd_435_);
lean_inc(v_fst_434_);
lean_dec(v_b_429_);
v___x_437_ = lean_box(0);
v_isShared_438_ = v_isSharedCheck_447_;
goto v_resetjp_436_;
}
v_resetjp_436_:
{
lean_object* v___x_439_; lean_object* v___x_440_; lean_object* v___x_441_; lean_object* v___x_443_; 
v___x_439_ = l_Signed_OrdinaryCells_cell(v_x_425_, v_y_426_, v_a_427_, v_i_430_);
v___x_440_ = lean_nat_add(v_snd_435_, v___x_439_);
lean_dec(v___x_439_);
lean_dec(v_snd_435_);
lean_inc(v___x_440_);
v___x_441_ = lean_array_push(v_fst_434_, v___x_440_);
if (v_isShared_438_ == 0)
{
lean_ctor_set(v___x_437_, 1, v___x_440_);
lean_ctor_set(v___x_437_, 0, v___x_441_);
v___x_443_ = v___x_437_;
goto v_reusejp_442_;
}
else
{
lean_object* v_reuseFailAlloc_446_; 
v_reuseFailAlloc_446_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_446_, 0, v___x_441_);
lean_ctor_set(v_reuseFailAlloc_446_, 1, v___x_440_);
v___x_443_ = v_reuseFailAlloc_446_;
goto v_reusejp_442_;
}
v_reusejp_442_:
{
lean_object* v___x_444_; 
v___x_444_ = lean_nat_add(v_i_430_, v_step_432_);
lean_dec(v_i_430_);
v_b_429_ = v___x_443_;
v_i_430_ = v___x_444_;
goto _start;
}
}
}
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___redArg___boxed(lean_object* v_x_448_, lean_object* v_y_449_, lean_object* v_a_450_, lean_object* v_range_451_, lean_object* v_b_452_, lean_object* v_i_453_){
_start:
{
lean_object* v_res_454_; 
v_res_454_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___redArg(v_x_448_, v_y_449_, v_a_450_, v_range_451_, v_b_452_, v_i_453_);
lean_dec_ref(v_range_451_);
lean_dec(v_a_450_);
lean_dec_ref(v_y_449_);
lean_dec_ref(v_x_448_);
return v_res_454_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_sums(lean_object* v_x_466_, lean_object* v_y_467_, lean_object* v_a_468_){
_start:
{
lean_object* v_b_469_; lean_object* v___x_470_; lean_object* v___x_471_; lean_object* v___x_472_; lean_object* v_fst_473_; 
v_b_469_ = lean_unsigned_to_nat(0u);
v___x_470_ = ((lean_object*)(l_Signed_OrdinaryCells_sums___closed__1));
v___x_471_ = ((lean_object*)(l_Signed_OrdinaryCells_sums___closed__2));
v___x_472_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___redArg(v_x_466_, v_y_467_, v_a_468_, v___x_470_, v___x_471_, v_b_469_);
v_fst_473_ = lean_ctor_get(v___x_472_, 0);
lean_inc(v_fst_473_);
lean_dec_ref(v___x_472_);
return v_fst_473_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_sums___boxed(lean_object* v_x_474_, lean_object* v_y_475_, lean_object* v_a_476_){
_start:
{
lean_object* v_res_477_; 
v_res_477_ = l_Signed_OrdinaryCells_sums(v_x_474_, v_y_475_, v_a_476_);
lean_dec(v_a_476_);
lean_dec_ref(v_y_475_);
lean_dec_ref(v_x_474_);
return v_res_477_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0(lean_object* v_x_478_, lean_object* v_y_479_, lean_object* v_a_480_, lean_object* v_range_481_, lean_object* v_b_482_, lean_object* v_i_483_, lean_object* v_hs_484_, lean_object* v_hl_485_){
_start:
{
lean_object* v___x_486_; 
v___x_486_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___redArg(v_x_478_, v_y_479_, v_a_480_, v_range_481_, v_b_482_, v_i_483_);
return v___x_486_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0___boxed(lean_object* v_x_487_, lean_object* v_y_488_, lean_object* v_a_489_, lean_object* v_range_490_, lean_object* v_b_491_, lean_object* v_i_492_, lean_object* v_hs_493_, lean_object* v_hl_494_){
_start:
{
lean_object* v_res_495_; 
v_res_495_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_sums_spec__0(v_x_487_, v_y_488_, v_a_489_, v_range_490_, v_b_491_, v_i_492_, v_hs_493_, v_hl_494_);
lean_dec_ref(v_range_490_);
lean_dec(v_a_489_);
lean_dec_ref(v_y_488_);
lean_dec_ref(v_x_487_);
return v_res_495_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__7(void){
_start:
{
lean_object* v___x_509_; lean_object* v___x_510_; 
v___x_509_ = lean_unsigned_to_nat(9u);
v___x_510_ = lean_nat_to_int(v___x_509_);
return v___x_510_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__12(void){
_start:
{
lean_object* v___x_517_; lean_object* v___x_518_; 
v___x_517_ = lean_unsigned_to_nat(6u);
v___x_518_ = lean_nat_to_int(v___x_517_);
return v___x_518_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__17(void){
_start:
{
lean_object* v___x_525_; lean_object* v___x_526_; 
v___x_525_ = lean_unsigned_to_nat(10u);
v___x_526_ = lean_nat_to_int(v___x_525_);
return v___x_526_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__22(void){
_start:
{
lean_object* v___x_533_; lean_object* v___x_534_; 
v___x_533_ = lean_unsigned_to_nat(11u);
v___x_534_ = lean_nat_to_int(v___x_533_);
return v___x_534_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__24(void){
_start:
{
lean_object* v___x_536_; lean_object* v___x_537_; 
v___x_536_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__0));
v___x_537_ = lean_string_length(v___x_536_);
return v___x_537_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__25(void){
_start:
{
lean_object* v___x_538_; lean_object* v___x_539_; 
v___x_538_ = lean_obj_once(&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__24, &l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__24_once, _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__24);
v___x_539_ = lean_nat_to_int(v___x_538_);
return v___x_539_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___redArg(lean_object* v_x_544_){
_start:
{
lean_object* v_rects_545_; lean_object* v_n1_546_; lean_object* v_n2_547_; lean_object* v_credit_548_; lean_object* v_slack_549_; lean_object* v_highest_550_; lean_object* v___x_551_; lean_object* v___x_552_; lean_object* v___x_553_; lean_object* v___x_554_; lean_object* v___x_555_; lean_object* v___x_556_; uint8_t v___x_557_; lean_object* v___x_558_; lean_object* v___x_559_; lean_object* v___x_560_; lean_object* v___x_561_; lean_object* v___x_562_; lean_object* v___x_563_; lean_object* v___x_564_; lean_object* v___x_565_; lean_object* v___x_566_; lean_object* v___x_567_; lean_object* v___x_568_; lean_object* v___x_569_; lean_object* v___x_570_; lean_object* v___x_571_; lean_object* v___x_572_; lean_object* v___x_573_; lean_object* v___x_574_; lean_object* v___x_575_; lean_object* v___x_576_; lean_object* v___x_577_; lean_object* v___x_578_; lean_object* v___x_579_; lean_object* v___x_580_; lean_object* v___x_581_; lean_object* v___x_582_; lean_object* v___x_583_; lean_object* v___x_584_; lean_object* v___x_585_; lean_object* v___x_586_; lean_object* v___x_587_; lean_object* v___x_588_; lean_object* v___x_589_; lean_object* v___x_590_; lean_object* v___x_591_; lean_object* v___x_592_; lean_object* v___x_593_; lean_object* v___x_594_; lean_object* v___x_595_; lean_object* v___x_596_; lean_object* v___x_597_; lean_object* v___x_598_; lean_object* v___x_599_; lean_object* v___x_600_; lean_object* v___x_601_; lean_object* v___x_602_; lean_object* v___x_603_; lean_object* v___x_604_; lean_object* v___x_605_; lean_object* v___x_606_; lean_object* v___x_607_; lean_object* v___x_608_; lean_object* v___x_609_; lean_object* v___x_610_; lean_object* v___x_611_; lean_object* v___x_612_; lean_object* v___x_613_; lean_object* v___x_614_; lean_object* v___x_615_; lean_object* v___x_616_; lean_object* v___x_617_; lean_object* v___x_618_; lean_object* v___x_619_; lean_object* v___x_620_; lean_object* v___x_621_; 
v_rects_545_ = lean_ctor_get(v_x_544_, 0);
lean_inc(v_rects_545_);
v_n1_546_ = lean_ctor_get(v_x_544_, 1);
lean_inc(v_n1_546_);
v_n2_547_ = lean_ctor_get(v_x_544_, 2);
lean_inc(v_n2_547_);
v_credit_548_ = lean_ctor_get(v_x_544_, 3);
lean_inc(v_credit_548_);
v_slack_549_ = lean_ctor_get(v_x_544_, 4);
lean_inc(v_slack_549_);
v_highest_550_ = lean_ctor_get(v_x_544_, 5);
lean_inc(v_highest_550_);
lean_dec_ref(v_x_544_);
v___x_551_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__5));
v___x_552_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__6));
v___x_553_ = lean_obj_once(&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__7, &l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__7_once, _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__7);
v___x_554_ = l_Nat_reprFast(v_rects_545_);
v___x_555_ = lean_alloc_ctor(3, 1, 0);
lean_ctor_set(v___x_555_, 0, v___x_554_);
v___x_556_ = lean_alloc_ctor(4, 2, 0);
lean_ctor_set(v___x_556_, 0, v___x_553_);
lean_ctor_set(v___x_556_, 1, v___x_555_);
v___x_557_ = 0;
v___x_558_ = lean_alloc_ctor(6, 1, 1);
lean_ctor_set(v___x_558_, 0, v___x_556_);
lean_ctor_set_uint8(v___x_558_, sizeof(void*)*1, v___x_557_);
v___x_559_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_559_, 0, v___x_552_);
lean_ctor_set(v___x_559_, 1, v___x_558_);
v___x_560_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__9));
v___x_561_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_561_, 0, v___x_559_);
lean_ctor_set(v___x_561_, 1, v___x_560_);
v___x_562_ = lean_box(1);
v___x_563_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_563_, 0, v___x_561_);
lean_ctor_set(v___x_563_, 1, v___x_562_);
v___x_564_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__11));
v___x_565_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_565_, 0, v___x_563_);
lean_ctor_set(v___x_565_, 1, v___x_564_);
v___x_566_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_566_, 0, v___x_565_);
lean_ctor_set(v___x_566_, 1, v___x_551_);
v___x_567_ = lean_obj_once(&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__12, &l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__12_once, _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__12);
v___x_568_ = l_Nat_reprFast(v_n1_546_);
v___x_569_ = lean_alloc_ctor(3, 1, 0);
lean_ctor_set(v___x_569_, 0, v___x_568_);
v___x_570_ = lean_alloc_ctor(4, 2, 0);
lean_ctor_set(v___x_570_, 0, v___x_567_);
lean_ctor_set(v___x_570_, 1, v___x_569_);
v___x_571_ = lean_alloc_ctor(6, 1, 1);
lean_ctor_set(v___x_571_, 0, v___x_570_);
lean_ctor_set_uint8(v___x_571_, sizeof(void*)*1, v___x_557_);
v___x_572_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_572_, 0, v___x_566_);
lean_ctor_set(v___x_572_, 1, v___x_571_);
v___x_573_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_573_, 0, v___x_572_);
lean_ctor_set(v___x_573_, 1, v___x_560_);
v___x_574_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_574_, 0, v___x_573_);
lean_ctor_set(v___x_574_, 1, v___x_562_);
v___x_575_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__14));
v___x_576_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_576_, 0, v___x_574_);
lean_ctor_set(v___x_576_, 1, v___x_575_);
v___x_577_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_577_, 0, v___x_576_);
lean_ctor_set(v___x_577_, 1, v___x_551_);
v___x_578_ = l_Nat_reprFast(v_n2_547_);
v___x_579_ = lean_alloc_ctor(3, 1, 0);
lean_ctor_set(v___x_579_, 0, v___x_578_);
v___x_580_ = lean_alloc_ctor(4, 2, 0);
lean_ctor_set(v___x_580_, 0, v___x_567_);
lean_ctor_set(v___x_580_, 1, v___x_579_);
v___x_581_ = lean_alloc_ctor(6, 1, 1);
lean_ctor_set(v___x_581_, 0, v___x_580_);
lean_ctor_set_uint8(v___x_581_, sizeof(void*)*1, v___x_557_);
v___x_582_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_582_, 0, v___x_577_);
lean_ctor_set(v___x_582_, 1, v___x_581_);
v___x_583_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_583_, 0, v___x_582_);
lean_ctor_set(v___x_583_, 1, v___x_560_);
v___x_584_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_584_, 0, v___x_583_);
lean_ctor_set(v___x_584_, 1, v___x_562_);
v___x_585_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__16));
v___x_586_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_586_, 0, v___x_584_);
lean_ctor_set(v___x_586_, 1, v___x_585_);
v___x_587_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_587_, 0, v___x_586_);
lean_ctor_set(v___x_587_, 1, v___x_551_);
v___x_588_ = lean_obj_once(&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__17, &l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__17_once, _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__17);
v___x_589_ = l_Nat_reprFast(v_credit_548_);
v___x_590_ = lean_alloc_ctor(3, 1, 0);
lean_ctor_set(v___x_590_, 0, v___x_589_);
v___x_591_ = lean_alloc_ctor(4, 2, 0);
lean_ctor_set(v___x_591_, 0, v___x_588_);
lean_ctor_set(v___x_591_, 1, v___x_590_);
v___x_592_ = lean_alloc_ctor(6, 1, 1);
lean_ctor_set(v___x_592_, 0, v___x_591_);
lean_ctor_set_uint8(v___x_592_, sizeof(void*)*1, v___x_557_);
v___x_593_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_593_, 0, v___x_587_);
lean_ctor_set(v___x_593_, 1, v___x_592_);
v___x_594_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_594_, 0, v___x_593_);
lean_ctor_set(v___x_594_, 1, v___x_560_);
v___x_595_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_595_, 0, v___x_594_);
lean_ctor_set(v___x_595_, 1, v___x_562_);
v___x_596_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__19));
v___x_597_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_597_, 0, v___x_595_);
lean_ctor_set(v___x_597_, 1, v___x_596_);
v___x_598_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_598_, 0, v___x_597_);
lean_ctor_set(v___x_598_, 1, v___x_551_);
v___x_599_ = l_Nat_reprFast(v_slack_549_);
v___x_600_ = lean_alloc_ctor(3, 1, 0);
lean_ctor_set(v___x_600_, 0, v___x_599_);
v___x_601_ = lean_alloc_ctor(4, 2, 0);
lean_ctor_set(v___x_601_, 0, v___x_553_);
lean_ctor_set(v___x_601_, 1, v___x_600_);
v___x_602_ = lean_alloc_ctor(6, 1, 1);
lean_ctor_set(v___x_602_, 0, v___x_601_);
lean_ctor_set_uint8(v___x_602_, sizeof(void*)*1, v___x_557_);
v___x_603_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_603_, 0, v___x_598_);
lean_ctor_set(v___x_603_, 1, v___x_602_);
v___x_604_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_604_, 0, v___x_603_);
lean_ctor_set(v___x_604_, 1, v___x_560_);
v___x_605_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_605_, 0, v___x_604_);
lean_ctor_set(v___x_605_, 1, v___x_562_);
v___x_606_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__21));
v___x_607_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_607_, 0, v___x_605_);
lean_ctor_set(v___x_607_, 1, v___x_606_);
v___x_608_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_608_, 0, v___x_607_);
lean_ctor_set(v___x_608_, 1, v___x_551_);
v___x_609_ = lean_obj_once(&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__22, &l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__22_once, _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__22);
v___x_610_ = l_Nat_reprFast(v_highest_550_);
v___x_611_ = lean_alloc_ctor(3, 1, 0);
lean_ctor_set(v___x_611_, 0, v___x_610_);
v___x_612_ = lean_alloc_ctor(4, 2, 0);
lean_ctor_set(v___x_612_, 0, v___x_609_);
lean_ctor_set(v___x_612_, 1, v___x_611_);
v___x_613_ = lean_alloc_ctor(6, 1, 1);
lean_ctor_set(v___x_613_, 0, v___x_612_);
lean_ctor_set_uint8(v___x_613_, sizeof(void*)*1, v___x_557_);
v___x_614_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_614_, 0, v___x_608_);
lean_ctor_set(v___x_614_, 1, v___x_613_);
v___x_615_ = lean_obj_once(&l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__25, &l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__25_once, _init_l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__25);
v___x_616_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__26));
v___x_617_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_617_, 0, v___x_616_);
lean_ctor_set(v___x_617_, 1, v___x_614_);
v___x_618_ = ((lean_object*)(l_Signed_OrdinaryCells_instReprTotals_repr___redArg___closed__27));
v___x_619_ = lean_alloc_ctor(5, 2, 0);
lean_ctor_set(v___x_619_, 0, v___x_617_);
lean_ctor_set(v___x_619_, 1, v___x_618_);
v___x_620_ = lean_alloc_ctor(4, 2, 0);
lean_ctor_set(v___x_620_, 0, v___x_615_);
lean_ctor_set(v___x_620_, 1, v___x_619_);
v___x_621_ = lean_alloc_ctor(6, 1, 1);
lean_ctor_set(v___x_621_, 0, v___x_620_);
lean_ctor_set_uint8(v___x_621_, sizeof(void*)*1, v___x_557_);
return v___x_621_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_instReprTotals_repr(lean_object* v_x_622_, lean_object* v_prec_623_){
_start:
{
lean_object* v___x_624_; 
v___x_624_ = l_Signed_OrdinaryCells_instReprTotals_repr___redArg(v_x_622_);
return v___x_624_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_instReprTotals_repr___boxed(lean_object* v_x_625_, lean_object* v_prec_626_){
_start:
{
lean_object* v_res_627_; 
v_res_627_ = l_Signed_OrdinaryCells_instReprTotals_repr(v_x_625_, v_prec_626_);
lean_dec(v_prec_626_);
return v_res_627_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___lam__0(lean_object* v___x_630_, lean_object* v___x_631_, lean_object* v_rects_632_, lean_object* v_j_633_){
_start:
{
lean_object* v___y_635_; lean_object* v___x_640_; uint8_t v___x_641_; 
v___x_640_ = lean_array_get_size(v___x_630_);
v___x_641_ = lean_nat_dec_lt(v_j_633_, v___x_640_);
if (v___x_641_ == 0)
{
v___y_635_ = v_rects_632_;
goto v___jp_634_;
}
else
{
lean_object* v___x_642_; 
v___x_642_ = lean_array_fget_borrowed(v___x_630_, v_j_633_);
v___y_635_ = v___x_642_;
goto v___jp_634_;
}
v___jp_634_:
{
lean_object* v___x_636_; uint8_t v___x_637_; 
v___x_636_ = lean_array_get_size(v___x_630_);
v___x_637_ = lean_nat_dec_lt(v___x_631_, v___x_636_);
if (v___x_637_ == 0)
{
lean_inc(v___y_635_);
return v___y_635_;
}
else
{
lean_object* v___x_638_; lean_object* v___x_639_; 
v___x_638_ = lean_array_fget_borrowed(v___x_630_, v___x_631_);
v___x_639_ = lean_nat_sub(v___y_635_, v___x_638_);
return v___x_639_;
}
}
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___lam__0___boxed(lean_object* v___x_643_, lean_object* v___x_644_, lean_object* v_rects_645_, lean_object* v_j_646_){
_start:
{
lean_object* v_res_647_; 
v_res_647_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___lam__0(v___x_643_, v___x_644_, v_rects_645_, v_j_646_);
lean_dec(v_j_646_);
lean_dec(v_rects_645_);
lean_dec(v___x_644_);
lean_dec_ref(v___x_643_);
return v_res_647_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg(lean_object* v_a_648_, lean_object* v___x_649_, lean_object* v___x_650_, lean_object* v___x_651_, lean_object* v_range_652_, lean_object* v_b_653_, lean_object* v_i_654_){
_start:
{
lean_object* v_stop_655_; lean_object* v_step_656_; uint8_t v___x_657_; 
v_stop_655_ = lean_ctor_get(v_range_652_, 1);
v_step_656_ = lean_ctor_get(v_range_652_, 2);
v___x_657_ = lean_nat_dec_lt(v_i_654_, v_stop_655_);
if (v___x_657_ == 0)
{
lean_dec(v_i_654_);
lean_dec(v_a_648_);
return v_b_653_;
}
else
{
lean_object* v_snd_658_; lean_object* v_snd_659_; lean_object* v_snd_660_; lean_object* v_snd_661_; lean_object* v_fst_662_; lean_object* v___x_664_; uint8_t v_isShared_665_; uint8_t v_isSharedCheck_774_; 
v_snd_658_ = lean_ctor_get(v_b_653_, 1);
lean_inc(v_snd_658_);
v_snd_659_ = lean_ctor_get(v_snd_658_, 1);
lean_inc(v_snd_659_);
v_snd_660_ = lean_ctor_get(v_snd_659_, 1);
lean_inc(v_snd_660_);
v_snd_661_ = lean_ctor_get(v_snd_660_, 1);
lean_inc(v_snd_661_);
v_fst_662_ = lean_ctor_get(v_b_653_, 0);
v_isSharedCheck_774_ = !lean_is_exclusive(v_b_653_);
if (v_isSharedCheck_774_ == 0)
{
lean_object* v_unused_775_; 
v_unused_775_ = lean_ctor_get(v_b_653_, 1);
lean_dec(v_unused_775_);
v___x_664_ = v_b_653_;
v_isShared_665_ = v_isSharedCheck_774_;
goto v_resetjp_663_;
}
else
{
lean_inc(v_fst_662_);
lean_dec(v_b_653_);
v___x_664_ = lean_box(0);
v_isShared_665_ = v_isSharedCheck_774_;
goto v_resetjp_663_;
}
v_resetjp_663_:
{
lean_object* v_fst_666_; lean_object* v___x_668_; uint8_t v_isShared_669_; uint8_t v_isSharedCheck_772_; 
v_fst_666_ = lean_ctor_get(v_snd_658_, 0);
v_isSharedCheck_772_ = !lean_is_exclusive(v_snd_658_);
if (v_isSharedCheck_772_ == 0)
{
lean_object* v_unused_773_; 
v_unused_773_ = lean_ctor_get(v_snd_658_, 1);
lean_dec(v_unused_773_);
v___x_668_ = v_snd_658_;
v_isShared_669_ = v_isSharedCheck_772_;
goto v_resetjp_667_;
}
else
{
lean_inc(v_fst_666_);
lean_dec(v_snd_658_);
v___x_668_ = lean_box(0);
v_isShared_669_ = v_isSharedCheck_772_;
goto v_resetjp_667_;
}
v_resetjp_667_:
{
lean_object* v_fst_670_; lean_object* v___x_672_; uint8_t v_isShared_673_; uint8_t v_isSharedCheck_770_; 
v_fst_670_ = lean_ctor_get(v_snd_659_, 0);
v_isSharedCheck_770_ = !lean_is_exclusive(v_snd_659_);
if (v_isSharedCheck_770_ == 0)
{
lean_object* v_unused_771_; 
v_unused_771_ = lean_ctor_get(v_snd_659_, 1);
lean_dec(v_unused_771_);
v___x_672_ = v_snd_659_;
v_isShared_673_ = v_isSharedCheck_770_;
goto v_resetjp_671_;
}
else
{
lean_inc(v_fst_670_);
lean_dec(v_snd_659_);
v___x_672_ = lean_box(0);
v_isShared_673_ = v_isSharedCheck_770_;
goto v_resetjp_671_;
}
v_resetjp_671_:
{
lean_object* v_fst_674_; lean_object* v___x_676_; uint8_t v_isShared_677_; uint8_t v_isSharedCheck_768_; 
v_fst_674_ = lean_ctor_get(v_snd_660_, 0);
v_isSharedCheck_768_ = !lean_is_exclusive(v_snd_660_);
if (v_isSharedCheck_768_ == 0)
{
lean_object* v_unused_769_; 
v_unused_769_ = lean_ctor_get(v_snd_660_, 1);
lean_dec(v_unused_769_);
v___x_676_ = v_snd_660_;
v_isShared_677_ = v_isSharedCheck_768_;
goto v_resetjp_675_;
}
else
{
lean_inc(v_fst_674_);
lean_dec(v_snd_660_);
v___x_676_ = lean_box(0);
v_isShared_677_ = v_isSharedCheck_768_;
goto v_resetjp_675_;
}
v_resetjp_675_:
{
lean_object* v_fst_678_; lean_object* v_snd_679_; lean_object* v___x_681_; uint8_t v_isShared_682_; uint8_t v_isSharedCheck_767_; 
v_fst_678_ = lean_ctor_get(v_snd_661_, 0);
v_snd_679_ = lean_ctor_get(v_snd_661_, 1);
v_isSharedCheck_767_ = !lean_is_exclusive(v_snd_661_);
if (v_isSharedCheck_767_ == 0)
{
v___x_681_ = v_snd_661_;
v_isShared_682_ = v_isSharedCheck_767_;
goto v_resetjp_680_;
}
else
{
lean_inc(v_snd_679_);
lean_inc(v_fst_678_);
lean_dec(v_snd_661_);
v___x_681_ = lean_box(0);
v_isShared_682_ = v_isSharedCheck_767_;
goto v_resetjp_680_;
}
v_resetjp_680_:
{
lean_object* v___x_683_; lean_object* v___x_684_; lean_object* v___x_685_; lean_object* v___x_686_; lean_object* v___x_687_; lean_object* v___x_688_; lean_object* v___x_689_; lean_object* v___x_690_; uint8_t v___x_691_; 
v___x_683_ = lean_unsigned_to_nat(1u);
v___x_684_ = lean_unsigned_to_nat(1000u);
v___x_685_ = lean_nat_mul(v___x_684_, v_a_648_);
v___x_686_ = lean_unsigned_to_nat(3240000u);
v___x_687_ = lean_nat_add(v___x_685_, v___x_686_);
lean_dec(v___x_685_);
v___x_688_ = lean_unsigned_to_nat(1169u);
v___x_689_ = lean_nat_add(v_i_654_, v___x_683_);
v___x_690_ = lean_nat_mul(v___x_688_, v___x_689_);
lean_dec(v___x_689_);
v___x_691_ = lean_nat_dec_lt(v___x_687_, v___x_690_);
if (v___x_691_ == 0)
{
lean_object* v___x_692_; lean_object* v_snd_693_; lean_object* v_fst_694_; lean_object* v___x_696_; uint8_t v_isShared_697_; uint8_t v_isSharedCheck_751_; 
lean_del_object(v___x_668_);
lean_del_object(v___x_664_);
lean_inc(v_i_654_);
lean_inc(v_a_648_);
v___x_692_ = l_Signed_OrdinaryCells_tops(v_a_648_, v_i_654_, v___x_649_);
v_snd_693_ = lean_ctor_get(v___x_692_, 1);
v_fst_694_ = lean_ctor_get(v___x_692_, 0);
v_isSharedCheck_751_ = !lean_is_exclusive(v___x_692_);
if (v_isSharedCheck_751_ == 0)
{
v___x_696_ = v___x_692_;
v_isShared_697_ = v_isSharedCheck_751_;
goto v_resetjp_695_;
}
else
{
lean_inc(v_snd_693_);
lean_inc(v_fst_694_);
lean_dec(v___x_692_);
v___x_696_ = lean_box(0);
v_isShared_697_ = v_isSharedCheck_751_;
goto v_resetjp_695_;
}
v_resetjp_695_:
{
lean_object* v_fst_698_; lean_object* v_snd_699_; lean_object* v___x_701_; uint8_t v_isShared_702_; uint8_t v_isSharedCheck_750_; 
v_fst_698_ = lean_ctor_get(v_snd_693_, 0);
v_snd_699_ = lean_ctor_get(v_snd_693_, 1);
v_isSharedCheck_750_ = !lean_is_exclusive(v_snd_693_);
if (v_isSharedCheck_750_ == 0)
{
v___x_701_ = v_snd_693_;
v_isShared_702_ = v_isSharedCheck_750_;
goto v_resetjp_700_;
}
else
{
lean_inc(v_snd_699_);
lean_inc(v_fst_698_);
lean_dec(v_snd_693_);
v___x_701_ = lean_box(0);
v_isShared_702_ = v_isSharedCheck_750_;
goto v_resetjp_700_;
}
v_resetjp_700_:
{
lean_object* v_rects_703_; lean_object* v___x_704_; lean_object* v___x_705_; lean_object* v___y_707_; lean_object* v___y_708_; lean_object* v___y_709_; lean_object* v___y_738_; lean_object* v___y_739_; lean_object* v___y_740_; lean_object* v___y_743_; lean_object* v___y_744_; lean_object* v___y_747_; uint8_t v___x_749_; 
v_rects_703_ = lean_unsigned_to_nat(0u);
v___x_704_ = lean_nat_sub(v___x_687_, v___x_690_);
lean_dec(v___x_690_);
lean_dec(v___x_687_);
v___x_705_ = lean_nat_add(v_fst_662_, v___x_683_);
lean_dec(v_fst_662_);
v___x_749_ = lean_nat_dec_le(v_fst_678_, v_snd_699_);
if (v___x_749_ == 0)
{
lean_dec(v_fst_678_);
v___y_747_ = v_snd_699_;
goto v___jp_746_;
}
else
{
lean_dec(v_snd_699_);
v___y_747_ = v_fst_678_;
goto v___jp_746_;
}
v___jp_706_:
{
lean_object* v___x_710_; lean_object* v___x_711_; lean_object* v___x_712_; lean_object* v___x_713_; lean_object* v___x_714_; lean_object* v___x_715_; lean_object* v___x_716_; lean_object* v___x_717_; lean_object* v___x_718_; lean_object* v___x_719_; lean_object* v___x_721_; 
v___x_710_ = lean_nat_sub(v_fst_694_, v___x_650_);
v___x_711_ = lean_nat_add(v_fst_666_, v___x_710_);
lean_dec(v___x_710_);
lean_dec(v_fst_666_);
v___x_712_ = lean_nat_sub(v___y_708_, v___x_650_);
v___x_713_ = lean_nat_add(v_fst_670_, v___x_712_);
lean_dec(v___x_712_);
lean_dec(v_fst_670_);
v___x_714_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___lam__0(v___x_651_, v___x_650_, v_rects_703_, v_fst_694_);
lean_dec(v_fst_694_);
v___x_715_ = lean_nat_add(v_fst_674_, v___x_714_);
lean_dec(v___x_714_);
lean_dec(v_fst_674_);
v___x_716_ = lean_unsigned_to_nat(2u);
v___x_717_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___lam__0(v___x_651_, v___x_650_, v_rects_703_, v___y_708_);
lean_dec(v___y_708_);
v___x_718_ = lean_nat_mul(v___x_716_, v___x_717_);
lean_dec(v___x_717_);
v___x_719_ = lean_nat_add(v___x_715_, v___x_718_);
lean_dec(v___x_718_);
lean_dec(v___x_715_);
if (v_isShared_702_ == 0)
{
lean_ctor_set(v___x_701_, 1, v___y_709_);
lean_ctor_set(v___x_701_, 0, v___y_707_);
v___x_721_ = v___x_701_;
goto v_reusejp_720_;
}
else
{
lean_object* v_reuseFailAlloc_736_; 
v_reuseFailAlloc_736_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_736_, 0, v___y_707_);
lean_ctor_set(v_reuseFailAlloc_736_, 1, v___y_709_);
v___x_721_ = v_reuseFailAlloc_736_;
goto v_reusejp_720_;
}
v_reusejp_720_:
{
lean_object* v___x_723_; 
if (v_isShared_697_ == 0)
{
lean_ctor_set(v___x_696_, 1, v___x_721_);
lean_ctor_set(v___x_696_, 0, v___x_719_);
v___x_723_ = v___x_696_;
goto v_reusejp_722_;
}
else
{
lean_object* v_reuseFailAlloc_735_; 
v_reuseFailAlloc_735_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_735_, 0, v___x_719_);
lean_ctor_set(v_reuseFailAlloc_735_, 1, v___x_721_);
v___x_723_ = v_reuseFailAlloc_735_;
goto v_reusejp_722_;
}
v_reusejp_722_:
{
lean_object* v___x_725_; 
if (v_isShared_682_ == 0)
{
lean_ctor_set(v___x_681_, 1, v___x_723_);
lean_ctor_set(v___x_681_, 0, v___x_713_);
v___x_725_ = v___x_681_;
goto v_reusejp_724_;
}
else
{
lean_object* v_reuseFailAlloc_734_; 
v_reuseFailAlloc_734_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_734_, 0, v___x_713_);
lean_ctor_set(v_reuseFailAlloc_734_, 1, v___x_723_);
v___x_725_ = v_reuseFailAlloc_734_;
goto v_reusejp_724_;
}
v_reusejp_724_:
{
lean_object* v___x_727_; 
if (v_isShared_677_ == 0)
{
lean_ctor_set(v___x_676_, 1, v___x_725_);
lean_ctor_set(v___x_676_, 0, v___x_711_);
v___x_727_ = v___x_676_;
goto v_reusejp_726_;
}
else
{
lean_object* v_reuseFailAlloc_733_; 
v_reuseFailAlloc_733_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_733_, 0, v___x_711_);
lean_ctor_set(v_reuseFailAlloc_733_, 1, v___x_725_);
v___x_727_ = v_reuseFailAlloc_733_;
goto v_reusejp_726_;
}
v_reusejp_726_:
{
lean_object* v___x_729_; 
if (v_isShared_673_ == 0)
{
lean_ctor_set(v___x_672_, 1, v___x_727_);
lean_ctor_set(v___x_672_, 0, v___x_705_);
v___x_729_ = v___x_672_;
goto v_reusejp_728_;
}
else
{
lean_object* v_reuseFailAlloc_732_; 
v_reuseFailAlloc_732_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_732_, 0, v___x_705_);
lean_ctor_set(v_reuseFailAlloc_732_, 1, v___x_727_);
v___x_729_ = v_reuseFailAlloc_732_;
goto v_reusejp_728_;
}
v_reusejp_728_:
{
lean_object* v___x_730_; 
v___x_730_ = lean_nat_add(v_i_654_, v_step_656_);
lean_dec(v_i_654_);
v_b_653_ = v___x_729_;
v_i_654_ = v___x_730_;
goto _start;
}
}
}
}
}
}
v___jp_737_:
{
uint8_t v___x_741_; 
v___x_741_ = lean_nat_dec_le(v_snd_679_, v___y_740_);
if (v___x_741_ == 0)
{
lean_dec(v___y_740_);
v___y_707_ = v___y_739_;
v___y_708_ = v___y_738_;
v___y_709_ = v_snd_679_;
goto v___jp_706_;
}
else
{
lean_dec(v_snd_679_);
v___y_707_ = v___y_739_;
v___y_708_ = v___y_738_;
v___y_709_ = v___y_740_;
goto v___jp_706_;
}
}
v___jp_742_:
{
uint8_t v___x_745_; 
v___x_745_ = lean_nat_dec_le(v_fst_694_, v___y_744_);
if (v___x_745_ == 0)
{
lean_inc(v_fst_694_);
v___y_738_ = v___y_744_;
v___y_739_ = v___y_743_;
v___y_740_ = v_fst_694_;
goto v___jp_737_;
}
else
{
lean_inc(v___y_744_);
v___y_738_ = v___y_744_;
v___y_739_ = v___y_743_;
v___y_740_ = v___y_744_;
goto v___jp_737_;
}
}
v___jp_746_:
{
uint8_t v___x_748_; 
v___x_748_ = l_Signed_OrdinaryCells_admits(v___x_704_, v_i_654_);
lean_dec(v___x_704_);
if (v___x_748_ == 0)
{
lean_dec(v_fst_698_);
v___y_743_ = v___y_747_;
v___y_744_ = v_rects_703_;
goto v___jp_742_;
}
else
{
v___y_743_ = v___y_747_;
v___y_744_ = v_fst_698_;
goto v___jp_742_;
}
}
}
}
}
else
{
lean_object* v___x_753_; 
lean_dec(v___x_690_);
lean_dec(v___x_687_);
lean_dec(v_i_654_);
lean_dec(v_a_648_);
if (v_isShared_682_ == 0)
{
v___x_753_ = v___x_681_;
goto v_reusejp_752_;
}
else
{
lean_object* v_reuseFailAlloc_766_; 
v_reuseFailAlloc_766_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_766_, 0, v_fst_678_);
lean_ctor_set(v_reuseFailAlloc_766_, 1, v_snd_679_);
v___x_753_ = v_reuseFailAlloc_766_;
goto v_reusejp_752_;
}
v_reusejp_752_:
{
lean_object* v___x_755_; 
if (v_isShared_677_ == 0)
{
lean_ctor_set(v___x_676_, 1, v___x_753_);
v___x_755_ = v___x_676_;
goto v_reusejp_754_;
}
else
{
lean_object* v_reuseFailAlloc_765_; 
v_reuseFailAlloc_765_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_765_, 0, v_fst_674_);
lean_ctor_set(v_reuseFailAlloc_765_, 1, v___x_753_);
v___x_755_ = v_reuseFailAlloc_765_;
goto v_reusejp_754_;
}
v_reusejp_754_:
{
lean_object* v___x_757_; 
if (v_isShared_673_ == 0)
{
lean_ctor_set(v___x_672_, 1, v___x_755_);
v___x_757_ = v___x_672_;
goto v_reusejp_756_;
}
else
{
lean_object* v_reuseFailAlloc_764_; 
v_reuseFailAlloc_764_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_764_, 0, v_fst_670_);
lean_ctor_set(v_reuseFailAlloc_764_, 1, v___x_755_);
v___x_757_ = v_reuseFailAlloc_764_;
goto v_reusejp_756_;
}
v_reusejp_756_:
{
lean_object* v___x_759_; 
if (v_isShared_669_ == 0)
{
lean_ctor_set(v___x_668_, 1, v___x_757_);
v___x_759_ = v___x_668_;
goto v_reusejp_758_;
}
else
{
lean_object* v_reuseFailAlloc_763_; 
v_reuseFailAlloc_763_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_763_, 0, v_fst_666_);
lean_ctor_set(v_reuseFailAlloc_763_, 1, v___x_757_);
v___x_759_ = v_reuseFailAlloc_763_;
goto v_reusejp_758_;
}
v_reusejp_758_:
{
lean_object* v___x_761_; 
if (v_isShared_665_ == 0)
{
lean_ctor_set(v___x_664_, 1, v___x_759_);
v___x_761_ = v___x_664_;
goto v_reusejp_760_;
}
else
{
lean_object* v_reuseFailAlloc_762_; 
v_reuseFailAlloc_762_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_762_, 0, v_fst_662_);
lean_ctor_set(v_reuseFailAlloc_762_, 1, v___x_759_);
v___x_761_ = v_reuseFailAlloc_762_;
goto v_reusejp_760_;
}
v_reusejp_760_:
{
return v___x_761_;
}
}
}
}
}
}
}
}
}
}
}
}
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg___boxed(lean_object* v_a_776_, lean_object* v___x_777_, lean_object* v___x_778_, lean_object* v___x_779_, lean_object* v_range_780_, lean_object* v_b_781_, lean_object* v_i_782_){
_start:
{
lean_object* v_res_783_; 
v_res_783_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg(v_a_776_, v___x_777_, v___x_778_, v___x_779_, v_range_780_, v_b_781_, v_i_782_);
lean_dec_ref(v_range_780_);
lean_dec_ref(v___x_779_);
lean_dec(v___x_778_);
lean_dec(v___x_777_);
return v_res_783_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg(lean_object* v_x_790_, lean_object* v_range_791_, lean_object* v_b_792_, lean_object* v_i_793_){
_start:
{
lean_object* v_stop_794_; lean_object* v_step_795_; uint8_t v___x_796_; 
v_stop_794_ = lean_ctor_get(v_range_791_, 1);
v_step_795_ = lean_ctor_get(v_range_791_, 2);
v___x_796_ = lean_nat_dec_lt(v_i_793_, v_stop_794_);
if (v___x_796_ == 0)
{
lean_dec(v_i_793_);
return v_b_792_;
}
else
{
lean_object* v_snd_797_; lean_object* v_snd_798_; lean_object* v_snd_799_; lean_object* v_snd_800_; lean_object* v_fst_801_; lean_object* v___x_803_; uint8_t v_isShared_804_; uint8_t v_isSharedCheck_930_; 
v_snd_797_ = lean_ctor_get(v_b_792_, 1);
lean_inc(v_snd_797_);
v_snd_798_ = lean_ctor_get(v_snd_797_, 1);
lean_inc(v_snd_798_);
v_snd_799_ = lean_ctor_get(v_snd_798_, 1);
lean_inc(v_snd_799_);
v_snd_800_ = lean_ctor_get(v_snd_799_, 1);
lean_inc(v_snd_800_);
v_fst_801_ = lean_ctor_get(v_b_792_, 0);
v_isSharedCheck_930_ = !lean_is_exclusive(v_b_792_);
if (v_isSharedCheck_930_ == 0)
{
lean_object* v_unused_931_; 
v_unused_931_ = lean_ctor_get(v_b_792_, 1);
lean_dec(v_unused_931_);
v___x_803_ = v_b_792_;
v_isShared_804_ = v_isSharedCheck_930_;
goto v_resetjp_802_;
}
else
{
lean_inc(v_fst_801_);
lean_dec(v_b_792_);
v___x_803_ = lean_box(0);
v_isShared_804_ = v_isSharedCheck_930_;
goto v_resetjp_802_;
}
v_resetjp_802_:
{
lean_object* v_fst_805_; lean_object* v___x_807_; uint8_t v_isShared_808_; uint8_t v_isSharedCheck_928_; 
v_fst_805_ = lean_ctor_get(v_snd_797_, 0);
v_isSharedCheck_928_ = !lean_is_exclusive(v_snd_797_);
if (v_isSharedCheck_928_ == 0)
{
lean_object* v_unused_929_; 
v_unused_929_ = lean_ctor_get(v_snd_797_, 1);
lean_dec(v_unused_929_);
v___x_807_ = v_snd_797_;
v_isShared_808_ = v_isSharedCheck_928_;
goto v_resetjp_806_;
}
else
{
lean_inc(v_fst_805_);
lean_dec(v_snd_797_);
v___x_807_ = lean_box(0);
v_isShared_808_ = v_isSharedCheck_928_;
goto v_resetjp_806_;
}
v_resetjp_806_:
{
lean_object* v_fst_809_; lean_object* v___x_811_; uint8_t v_isShared_812_; uint8_t v_isSharedCheck_926_; 
v_fst_809_ = lean_ctor_get(v_snd_798_, 0);
v_isSharedCheck_926_ = !lean_is_exclusive(v_snd_798_);
if (v_isSharedCheck_926_ == 0)
{
lean_object* v_unused_927_; 
v_unused_927_ = lean_ctor_get(v_snd_798_, 1);
lean_dec(v_unused_927_);
v___x_811_ = v_snd_798_;
v_isShared_812_ = v_isSharedCheck_926_;
goto v_resetjp_810_;
}
else
{
lean_inc(v_fst_809_);
lean_dec(v_snd_798_);
v___x_811_ = lean_box(0);
v_isShared_812_ = v_isSharedCheck_926_;
goto v_resetjp_810_;
}
v_resetjp_810_:
{
lean_object* v_fst_813_; lean_object* v___x_815_; uint8_t v_isShared_816_; uint8_t v_isSharedCheck_924_; 
v_fst_813_ = lean_ctor_get(v_snd_799_, 0);
v_isSharedCheck_924_ = !lean_is_exclusive(v_snd_799_);
if (v_isSharedCheck_924_ == 0)
{
lean_object* v_unused_925_; 
v_unused_925_ = lean_ctor_get(v_snd_799_, 1);
lean_dec(v_unused_925_);
v___x_815_ = v_snd_799_;
v_isShared_816_ = v_isSharedCheck_924_;
goto v_resetjp_814_;
}
else
{
lean_inc(v_fst_813_);
lean_dec(v_snd_799_);
v___x_815_ = lean_box(0);
v_isShared_816_ = v_isSharedCheck_924_;
goto v_resetjp_814_;
}
v_resetjp_814_:
{
lean_object* v_fst_817_; lean_object* v_snd_818_; lean_object* v___x_820_; uint8_t v_isShared_821_; uint8_t v_isSharedCheck_923_; 
v_fst_817_ = lean_ctor_get(v_snd_800_, 0);
v_snd_818_ = lean_ctor_get(v_snd_800_, 1);
v_isSharedCheck_923_ = !lean_is_exclusive(v_snd_800_);
if (v_isSharedCheck_923_ == 0)
{
v___x_820_ = v_snd_800_;
v_isShared_821_ = v_isSharedCheck_923_;
goto v_resetjp_819_;
}
else
{
lean_inc(v_snd_818_);
lean_inc(v_fst_817_);
lean_dec(v_snd_800_);
v___x_820_ = lean_box(0);
v_isShared_821_ = v_isSharedCheck_923_;
goto v_resetjp_819_;
}
v_resetjp_819_:
{
lean_object* v___x_822_; lean_object* v_slack_823_; lean_object* v_rects_824_; lean_object* v___x_825_; lean_object* v___y_827_; lean_object* v___y_828_; lean_object* v___x_911_; lean_object* v___y_913_; lean_object* v___x_919_; uint8_t v___x_920_; 
v___x_822_ = lean_unsigned_to_nat(1u);
v_slack_823_ = lean_unsigned_to_nat(1000000u);
v_rects_824_ = lean_unsigned_to_nat(0u);
v___x_825_ = lean_unsigned_to_nat(100u);
v___x_911_ = lean_nat_div(v_i_793_, v___x_825_);
v___x_919_ = lean_array_get_size(v_x_790_);
v___x_920_ = lean_nat_dec_lt(v___x_911_, v___x_919_);
if (v___x_920_ == 0)
{
lean_object* v___x_921_; 
v___x_921_ = ((lean_object*)(l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__1));
v___y_913_ = v___x_921_;
goto v___jp_912_;
}
else
{
lean_object* v___x_922_; 
v___x_922_ = lean_array_fget_borrowed(v_x_790_, v___x_911_);
v___y_913_ = v___x_922_;
goto v___jp_912_;
}
v___jp_826_:
{
lean_object* v___x_829_; lean_object* v___x_830_; lean_object* v___x_831_; lean_object* v___x_832_; lean_object* v___x_833_; lean_object* v___x_834_; lean_object* v___x_835_; lean_object* v___x_836_; lean_object* v___x_837_; lean_object* v___x_838_; lean_object* v___x_839_; lean_object* v___x_840_; lean_object* v___x_841_; lean_object* v___x_842_; lean_object* v___x_843_; lean_object* v___x_845_; 
v___x_829_ = l_Signed_OrdinaryCells_sums(v___y_827_, v___y_828_, v_i_793_);
v___x_830_ = lean_unsigned_to_nat(564000u);
v___x_831_ = lean_unsigned_to_nat(1414u);
v___x_832_ = lean_nat_add(v_i_793_, v___x_822_);
v___x_833_ = lean_nat_mul(v___x_831_, v___x_832_);
lean_dec(v___x_832_);
v___x_834_ = lean_unsigned_to_nat(9u);
v___x_835_ = lean_nat_add(v___x_833_, v___x_834_);
lean_dec(v___x_833_);
v___x_836_ = lean_unsigned_to_nat(10u);
v___x_837_ = lean_nat_div(v___x_835_, v___x_836_);
lean_dec(v___x_835_);
v___x_838_ = lean_nat_add(v___x_830_, v___x_837_);
lean_dec(v___x_837_);
v___x_839_ = lean_unsigned_to_nat(101u);
v___x_840_ = lean_nat_add(v___x_838_, v___x_839_);
v___x_841_ = lean_nat_sub(v___x_840_, v_slack_823_);
lean_dec(v___x_840_);
v___x_842_ = lean_nat_div(v___x_841_, v___x_825_);
lean_dec(v___x_841_);
v___x_843_ = ((lean_object*)(l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__0));
if (v_isShared_821_ == 0)
{
v___x_845_ = v___x_820_;
goto v_reusejp_844_;
}
else
{
lean_object* v_reuseFailAlloc_910_; 
v_reuseFailAlloc_910_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_910_, 0, v_fst_817_);
lean_ctor_set(v_reuseFailAlloc_910_, 1, v_snd_818_);
v___x_845_ = v_reuseFailAlloc_910_;
goto v_reusejp_844_;
}
v_reusejp_844_:
{
lean_object* v___x_847_; 
if (v_isShared_816_ == 0)
{
lean_ctor_set(v___x_815_, 1, v___x_845_);
v___x_847_ = v___x_815_;
goto v_reusejp_846_;
}
else
{
lean_object* v_reuseFailAlloc_909_; 
v_reuseFailAlloc_909_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_909_, 0, v_fst_813_);
lean_ctor_set(v_reuseFailAlloc_909_, 1, v___x_845_);
v___x_847_ = v_reuseFailAlloc_909_;
goto v_reusejp_846_;
}
v_reusejp_846_:
{
lean_object* v___x_849_; 
if (v_isShared_812_ == 0)
{
lean_ctor_set(v___x_811_, 1, v___x_847_);
v___x_849_ = v___x_811_;
goto v_reusejp_848_;
}
else
{
lean_object* v_reuseFailAlloc_908_; 
v_reuseFailAlloc_908_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_908_, 0, v_fst_809_);
lean_ctor_set(v_reuseFailAlloc_908_, 1, v___x_847_);
v___x_849_ = v_reuseFailAlloc_908_;
goto v_reusejp_848_;
}
v_reusejp_848_:
{
lean_object* v___x_851_; 
if (v_isShared_808_ == 0)
{
lean_ctor_set(v___x_807_, 1, v___x_849_);
v___x_851_ = v___x_807_;
goto v_reusejp_850_;
}
else
{
lean_object* v_reuseFailAlloc_907_; 
v_reuseFailAlloc_907_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_907_, 0, v_fst_805_);
lean_ctor_set(v_reuseFailAlloc_907_, 1, v___x_849_);
v___x_851_ = v_reuseFailAlloc_907_;
goto v_reusejp_850_;
}
v_reusejp_850_:
{
lean_object* v___x_853_; 
if (v_isShared_804_ == 0)
{
lean_ctor_set(v___x_803_, 1, v___x_851_);
v___x_853_ = v___x_803_;
goto v_reusejp_852_;
}
else
{
lean_object* v_reuseFailAlloc_906_; 
v_reuseFailAlloc_906_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_906_, 0, v_fst_801_);
lean_ctor_set(v_reuseFailAlloc_906_, 1, v___x_851_);
v___x_853_ = v_reuseFailAlloc_906_;
goto v_reusejp_852_;
}
v_reusejp_852_:
{
lean_object* v___x_854_; lean_object* v_snd_855_; lean_object* v_snd_856_; lean_object* v_snd_857_; lean_object* v_snd_858_; lean_object* v_fst_859_; lean_object* v___x_861_; uint8_t v_isShared_862_; uint8_t v_isSharedCheck_904_; 
lean_inc(v_i_793_);
v___x_854_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg(v_i_793_, v___x_838_, v___x_842_, v___x_829_, v___x_843_, v___x_853_, v_rects_824_);
lean_dec_ref(v___x_829_);
lean_dec(v___x_842_);
lean_dec(v___x_838_);
v_snd_855_ = lean_ctor_get(v___x_854_, 1);
lean_inc(v_snd_855_);
v_snd_856_ = lean_ctor_get(v_snd_855_, 1);
lean_inc(v_snd_856_);
v_snd_857_ = lean_ctor_get(v_snd_856_, 1);
lean_inc(v_snd_857_);
v_snd_858_ = lean_ctor_get(v_snd_857_, 1);
lean_inc(v_snd_858_);
v_fst_859_ = lean_ctor_get(v___x_854_, 0);
v_isSharedCheck_904_ = !lean_is_exclusive(v___x_854_);
if (v_isSharedCheck_904_ == 0)
{
lean_object* v_unused_905_; 
v_unused_905_ = lean_ctor_get(v___x_854_, 1);
lean_dec(v_unused_905_);
v___x_861_ = v___x_854_;
v_isShared_862_ = v_isSharedCheck_904_;
goto v_resetjp_860_;
}
else
{
lean_inc(v_fst_859_);
lean_dec(v___x_854_);
v___x_861_ = lean_box(0);
v_isShared_862_ = v_isSharedCheck_904_;
goto v_resetjp_860_;
}
v_resetjp_860_:
{
lean_object* v_fst_863_; lean_object* v___x_865_; uint8_t v_isShared_866_; uint8_t v_isSharedCheck_902_; 
v_fst_863_ = lean_ctor_get(v_snd_855_, 0);
v_isSharedCheck_902_ = !lean_is_exclusive(v_snd_855_);
if (v_isSharedCheck_902_ == 0)
{
lean_object* v_unused_903_; 
v_unused_903_ = lean_ctor_get(v_snd_855_, 1);
lean_dec(v_unused_903_);
v___x_865_ = v_snd_855_;
v_isShared_866_ = v_isSharedCheck_902_;
goto v_resetjp_864_;
}
else
{
lean_inc(v_fst_863_);
lean_dec(v_snd_855_);
v___x_865_ = lean_box(0);
v_isShared_866_ = v_isSharedCheck_902_;
goto v_resetjp_864_;
}
v_resetjp_864_:
{
lean_object* v_fst_867_; lean_object* v___x_869_; uint8_t v_isShared_870_; uint8_t v_isSharedCheck_900_; 
v_fst_867_ = lean_ctor_get(v_snd_856_, 0);
v_isSharedCheck_900_ = !lean_is_exclusive(v_snd_856_);
if (v_isSharedCheck_900_ == 0)
{
lean_object* v_unused_901_; 
v_unused_901_ = lean_ctor_get(v_snd_856_, 1);
lean_dec(v_unused_901_);
v___x_869_ = v_snd_856_;
v_isShared_870_ = v_isSharedCheck_900_;
goto v_resetjp_868_;
}
else
{
lean_inc(v_fst_867_);
lean_dec(v_snd_856_);
v___x_869_ = lean_box(0);
v_isShared_870_ = v_isSharedCheck_900_;
goto v_resetjp_868_;
}
v_resetjp_868_:
{
lean_object* v_fst_871_; lean_object* v___x_873_; uint8_t v_isShared_874_; uint8_t v_isSharedCheck_898_; 
v_fst_871_ = lean_ctor_get(v_snd_857_, 0);
v_isSharedCheck_898_ = !lean_is_exclusive(v_snd_857_);
if (v_isSharedCheck_898_ == 0)
{
lean_object* v_unused_899_; 
v_unused_899_ = lean_ctor_get(v_snd_857_, 1);
lean_dec(v_unused_899_);
v___x_873_ = v_snd_857_;
v_isShared_874_ = v_isSharedCheck_898_;
goto v_resetjp_872_;
}
else
{
lean_inc(v_fst_871_);
lean_dec(v_snd_857_);
v___x_873_ = lean_box(0);
v_isShared_874_ = v_isSharedCheck_898_;
goto v_resetjp_872_;
}
v_resetjp_872_:
{
lean_object* v_fst_875_; lean_object* v_snd_876_; lean_object* v___x_878_; uint8_t v_isShared_879_; uint8_t v_isSharedCheck_897_; 
v_fst_875_ = lean_ctor_get(v_snd_858_, 0);
v_snd_876_ = lean_ctor_get(v_snd_858_, 1);
v_isSharedCheck_897_ = !lean_is_exclusive(v_snd_858_);
if (v_isSharedCheck_897_ == 0)
{
v___x_878_ = v_snd_858_;
v_isShared_879_ = v_isSharedCheck_897_;
goto v_resetjp_877_;
}
else
{
lean_inc(v_snd_876_);
lean_inc(v_fst_875_);
lean_dec(v_snd_858_);
v___x_878_ = lean_box(0);
v_isShared_879_ = v_isSharedCheck_897_;
goto v_resetjp_877_;
}
v_resetjp_877_:
{
lean_object* v___x_881_; 
if (v_isShared_879_ == 0)
{
v___x_881_ = v___x_878_;
goto v_reusejp_880_;
}
else
{
lean_object* v_reuseFailAlloc_896_; 
v_reuseFailAlloc_896_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_896_, 0, v_fst_875_);
lean_ctor_set(v_reuseFailAlloc_896_, 1, v_snd_876_);
v___x_881_ = v_reuseFailAlloc_896_;
goto v_reusejp_880_;
}
v_reusejp_880_:
{
lean_object* v___x_883_; 
if (v_isShared_874_ == 0)
{
lean_ctor_set(v___x_873_, 1, v___x_881_);
v___x_883_ = v___x_873_;
goto v_reusejp_882_;
}
else
{
lean_object* v_reuseFailAlloc_895_; 
v_reuseFailAlloc_895_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_895_, 0, v_fst_871_);
lean_ctor_set(v_reuseFailAlloc_895_, 1, v___x_881_);
v___x_883_ = v_reuseFailAlloc_895_;
goto v_reusejp_882_;
}
v_reusejp_882_:
{
lean_object* v___x_885_; 
if (v_isShared_870_ == 0)
{
lean_ctor_set(v___x_869_, 1, v___x_883_);
v___x_885_ = v___x_869_;
goto v_reusejp_884_;
}
else
{
lean_object* v_reuseFailAlloc_894_; 
v_reuseFailAlloc_894_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_894_, 0, v_fst_867_);
lean_ctor_set(v_reuseFailAlloc_894_, 1, v___x_883_);
v___x_885_ = v_reuseFailAlloc_894_;
goto v_reusejp_884_;
}
v_reusejp_884_:
{
lean_object* v___x_887_; 
if (v_isShared_866_ == 0)
{
lean_ctor_set(v___x_865_, 1, v___x_885_);
v___x_887_ = v___x_865_;
goto v_reusejp_886_;
}
else
{
lean_object* v_reuseFailAlloc_893_; 
v_reuseFailAlloc_893_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_893_, 0, v_fst_863_);
lean_ctor_set(v_reuseFailAlloc_893_, 1, v___x_885_);
v___x_887_ = v_reuseFailAlloc_893_;
goto v_reusejp_886_;
}
v_reusejp_886_:
{
lean_object* v___x_889_; 
if (v_isShared_862_ == 0)
{
lean_ctor_set(v___x_861_, 1, v___x_887_);
v___x_889_ = v___x_861_;
goto v_reusejp_888_;
}
else
{
lean_object* v_reuseFailAlloc_892_; 
v_reuseFailAlloc_892_ = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(v_reuseFailAlloc_892_, 0, v_fst_859_);
lean_ctor_set(v_reuseFailAlloc_892_, 1, v___x_887_);
v___x_889_ = v_reuseFailAlloc_892_;
goto v_reusejp_888_;
}
v_reusejp_888_:
{
lean_object* v___x_890_; 
v___x_890_ = lean_nat_add(v_i_793_, v_step_795_);
lean_dec(v_i_793_);
v_b_792_ = v___x_889_;
v_i_793_ = v___x_890_;
goto _start;
}
}
}
}
}
}
}
}
}
}
}
}
}
}
}
}
v___jp_912_:
{
lean_object* v___x_914_; lean_object* v___x_915_; uint8_t v___x_916_; 
v___x_914_ = lean_nat_add(v___x_911_, v___x_822_);
lean_dec(v___x_911_);
v___x_915_ = lean_array_get_size(v_x_790_);
v___x_916_ = lean_nat_dec_lt(v___x_914_, v___x_915_);
if (v___x_916_ == 0)
{
lean_object* v___x_917_; 
lean_dec(v___x_914_);
v___x_917_ = ((lean_object*)(l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___closed__1));
v___y_827_ = v___y_913_;
v___y_828_ = v___x_917_;
goto v___jp_826_;
}
else
{
lean_object* v___x_918_; 
v___x_918_ = lean_array_fget_borrowed(v_x_790_, v___x_914_);
lean_dec(v___x_914_);
v___y_827_ = v___y_913_;
v___y_828_ = v___x_918_;
goto v___jp_826_;
}
}
}
}
}
}
}
}
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg___boxed(lean_object* v_x_932_, lean_object* v_range_933_, lean_object* v_b_934_, lean_object* v_i_935_){
_start:
{
lean_object* v_res_936_; 
v_res_936_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg(v_x_932_, v_range_933_, v_b_934_, v_i_935_);
lean_dec_ref(v_range_933_);
lean_dec_ref(v_x_932_);
return v_res_936_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_compute(lean_object* v_x_952_, lean_object* v_n_953_){
_start:
{
lean_object* v_rects_954_; lean_object* v___x_955_; lean_object* v___x_956_; lean_object* v___x_957_; lean_object* v___x_958_; lean_object* v_snd_959_; lean_object* v_snd_960_; lean_object* v_snd_961_; lean_object* v_snd_962_; lean_object* v_fst_963_; lean_object* v_fst_964_; lean_object* v_fst_965_; lean_object* v_fst_966_; lean_object* v_fst_967_; lean_object* v_snd_968_; lean_object* v___x_969_; 
v_rects_954_ = lean_unsigned_to_nat(0u);
v___x_955_ = lean_unsigned_to_nat(1u);
v___x_956_ = lean_alloc_ctor(0, 3, 0);
lean_ctor_set(v___x_956_, 0, v_rects_954_);
lean_ctor_set(v___x_956_, 1, v_n_953_);
lean_ctor_set(v___x_956_, 2, v___x_955_);
v___x_957_ = ((lean_object*)(l_Signed_OrdinaryCells_compute___closed__4));
v___x_958_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg(v_x_952_, v___x_956_, v___x_957_, v_rects_954_);
lean_dec_ref_known(v___x_956_, 3);
v_snd_959_ = lean_ctor_get(v___x_958_, 1);
lean_inc(v_snd_959_);
v_snd_960_ = lean_ctor_get(v_snd_959_, 1);
lean_inc(v_snd_960_);
v_snd_961_ = lean_ctor_get(v_snd_960_, 1);
lean_inc(v_snd_961_);
v_snd_962_ = lean_ctor_get(v_snd_961_, 1);
lean_inc(v_snd_962_);
v_fst_963_ = lean_ctor_get(v___x_958_, 0);
lean_inc(v_fst_963_);
lean_dec_ref(v___x_958_);
v_fst_964_ = lean_ctor_get(v_snd_959_, 0);
lean_inc(v_fst_964_);
lean_dec(v_snd_959_);
v_fst_965_ = lean_ctor_get(v_snd_960_, 0);
lean_inc(v_fst_965_);
lean_dec(v_snd_960_);
v_fst_966_ = lean_ctor_get(v_snd_961_, 0);
lean_inc(v_fst_966_);
lean_dec(v_snd_961_);
v_fst_967_ = lean_ctor_get(v_snd_962_, 0);
lean_inc(v_fst_967_);
v_snd_968_ = lean_ctor_get(v_snd_962_, 1);
lean_inc(v_snd_968_);
lean_dec(v_snd_962_);
v___x_969_ = lean_alloc_ctor(0, 6, 0);
lean_ctor_set(v___x_969_, 0, v_fst_963_);
lean_ctor_set(v___x_969_, 1, v_fst_964_);
lean_ctor_set(v___x_969_, 2, v_fst_965_);
lean_ctor_set(v___x_969_, 3, v_fst_966_);
lean_ctor_set(v___x_969_, 4, v_fst_967_);
lean_ctor_set(v___x_969_, 5, v_snd_968_);
return v___x_969_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_compute___boxed(lean_object* v_x_970_, lean_object* v_n_971_){
_start:
{
lean_object* v_res_972_; 
v_res_972_ = l_Signed_OrdinaryCells_compute(v_x_970_, v_n_971_);
lean_dec_ref(v_x_970_);
return v_res_972_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0(lean_object* v_a_973_, lean_object* v___x_974_, lean_object* v___x_975_, lean_object* v___x_976_, lean_object* v_range_977_, lean_object* v_b_978_, lean_object* v_i_979_, lean_object* v_hs_980_, lean_object* v_hl_981_){
_start:
{
lean_object* v___x_982_; 
v___x_982_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___redArg(v_a_973_, v___x_974_, v___x_975_, v___x_976_, v_range_977_, v_b_978_, v_i_979_);
return v___x_982_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0___boxed(lean_object* v_a_983_, lean_object* v___x_984_, lean_object* v___x_985_, lean_object* v___x_986_, lean_object* v_range_987_, lean_object* v_b_988_, lean_object* v_i_989_, lean_object* v_hs_990_, lean_object* v_hl_991_){
_start:
{
lean_object* v_res_992_; 
v_res_992_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__0(v_a_983_, v___x_984_, v___x_985_, v___x_986_, v_range_987_, v_b_988_, v_i_989_, v_hs_990_, v_hl_991_);
lean_dec_ref(v_range_987_);
lean_dec_ref(v___x_986_);
lean_dec(v___x_985_);
lean_dec(v___x_984_);
return v_res_992_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1(lean_object* v_x_993_, lean_object* v_range_994_, lean_object* v_b_995_, lean_object* v_i_996_, lean_object* v_hs_997_, lean_object* v_hl_998_){
_start:
{
lean_object* v___x_999_; 
v___x_999_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___redArg(v_x_993_, v_range_994_, v_b_995_, v_i_996_);
return v___x_999_;
}
}
LEAN_EXPORT lean_object* l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1___boxed(lean_object* v_x_1000_, lean_object* v_range_1001_, lean_object* v_b_1002_, lean_object* v_i_1003_, lean_object* v_hs_1004_, lean_object* v_hl_1005_){
_start:
{
lean_object* v_res_1006_; 
v_res_1006_ = l___private_Init_Data_Range_Basic_0__Std_Legacy_Range_forIn_x27_loop___at___00Signed_OrdinaryCells_compute_spec__1(v_x_1000_, v_range_1001_, v_b_1002_, v_i_1003_, v_hs_1004_, v_hl_1005_);
lean_dec_ref(v_range_1001_);
lean_dec_ref(v_x_1000_);
return v_res_1006_;
}
}
static lean_object* _init_l_Signed_OrdinaryCells_awarded___closed__0(void){
_start:
{
lean_object* v___x_1007_; 
v___x_1007_ = lean_cstr_to_nat("143903488256000000000000000");
return v___x_1007_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_awarded(lean_object* v_t_1008_){
_start:
{
lean_object* v_credit_1009_; lean_object* v___x_1010_; lean_object* v___x_1011_; lean_object* v___x_1012_; lean_object* v___x_1013_; 
v_credit_1009_ = lean_ctor_get(v_t_1008_, 3);
v___x_1010_ = lean_unsigned_to_nat(1000000000u);
v___x_1011_ = lean_nat_mul(v_credit_1009_, v___x_1010_);
v___x_1012_ = lean_obj_once(&l_Signed_OrdinaryCells_awarded___closed__0, &l_Signed_OrdinaryCells_awarded___closed__0_once, _init_l_Signed_OrdinaryCells_awarded___closed__0);
v___x_1013_ = lean_nat_div(v___x_1011_, v___x_1012_);
lean_dec(v___x_1011_);
return v___x_1013_;
}
}
LEAN_EXPORT lean_object* l_Signed_OrdinaryCells_awarded___boxed(lean_object* v_t_1014_){
_start:
{
lean_object* v_res_1015_; 
v_res_1015_ = l_Signed_OrdinaryCells_awarded(v_t_1014_);
lean_dec_ref(v_t_1014_);
return v_res_1015_;
}
}
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_Init(uint8_t builtin);
lean_object* initialize_FormData(uint8_t builtin);
void lean_initialize_runtime_module();
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_CellCheck(uint8_t builtin) {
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
res = initialize_FormData(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
