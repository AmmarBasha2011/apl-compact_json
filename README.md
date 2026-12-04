# مكتبة compact_json للغة APL

مكتبة compact_json للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `compact_json`.

## التثبيت

```
عمار مكتبة تحميل compact_json
```

أو من داخل مشروعك:

```apl
استورد compact_json
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `compact_json`، فلازم تكون متسطبة:

```
pip install compact-json
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 36، الثوابت: 15).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند` | `compact_json.formatter.JsonValueKind` | دالة |
| `كومباكت_جسون_فورماتير_فورمات` | `compact_json.formatter.Format` | دالة |
| `كومباكت_جسون_فورماتير_فورماتيد_نود` | `compact_json.formatter.FormattedNode` | دالة |
| `كومباكت_جسون_فورماتير_فورماتيد_نود_كلينوب` | `compact_json.formatter.FormattedNode.cleanup` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير` | `compact_json.formatter.Formatter` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_جلب_بروبيرتي_إحصاءات` | `compact_json.formatter.Formatter.get_property_stats` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_جلب_قائمة_إحصاءات` | `compact_json.formatter.Formatter.get_list_stats` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_جوستيفي_باراليل_أرقام` | `compact_json.formatter.Formatter.justify_parallel_numbers` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_سيرياليز` | `compact_json.formatter.Formatter.serialize` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فرّغ` | `compact_json.formatter.Formatter.dump` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قائمة_قائمة` | `compact_json.formatter.Formatter.format_table_list_list` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قائمة_قاموس` | `compact_json.formatter.Formatter.format_table_list_dict` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قاموس_قائمة` | `compact_json.formatter.Formatter.format_table_dict_list` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_تابل_قاموس_قاموس` | `compact_json.formatter.Formatter.format_table_dict_dict` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_سيمبل` | `compact_json.formatter.Formatter.format_simple` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة` | `compact_json.formatter.Formatter.format_list` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_تابل_رو` | `compact_json.formatter.Formatter.format_list_table_row` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_مولتيلين_كومباكت` | `compact_json.formatter.Formatter.format_list_multiline_compact` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_يكسبانديد` | `compact_json.formatter.Formatter.format_list_expanded` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قائمة_ينلين` | `compact_json.formatter.Formatter.format_list_inline` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس` | `compact_json.formatter.Formatter.format_dict` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_تابل_رو` | `compact_json.formatter.Formatter.format_dict_table_row` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_مولتيلين_كومباكت` | `compact_json.formatter.Formatter.format_dict_multiline_compact` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_يكسبانديد` | `compact_json.formatter.Formatter.format_dict_expanded` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_قاموس_ينلين` | `compact_json.formatter.Formatter.format_dict_inline` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_فورمات_يليمينت` | `compact_json.formatter.Formatter.format_element` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_كومبين` | `compact_json.formatter.Formatter.combine` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_نص_طول` | `compact_json.formatter.Formatter.str_len` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_يمبتي_قائمة` | `compact_json.formatter.Formatter.empty_list` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_يمبتي_قاموس` | `compact_json.formatter.Formatter.empty_dict` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_يندينت` | `compact_json.formatter.Formatter.indent` | دالة |
| `كومباكت_جسون_فورماتير_فورماتير_ينيت_ينتيرنالس` | `compact_json.formatter.Formatter.init_internals` | دالة |
| `كومباكت_جسون_فورماتير_كولومن_إحصاءات` | `compact_json.formatter.ColumnStats` | دالة |
| `كومباكت_جسون_فورماتير_كولومن_إحصاءات_حدّث` | `compact_json.formatter.ColumnStats.update` | دالة |
| `كومباكت_جسون_فورماتير_كولومن_إحصاءات_فورمات_قيمة` | `compact_json.formatter.ColumnStats.format_value` | دالة |
| `كومباكت_جسون_فورماتير_يول_ستيل` | `compact_json.formatter.EolStyle` | دالة |
| `كومباكت_جسون_فورماتير_TYPE_تشيكينج` | `compact_json.formatter.TYPE_CHECKING` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_DICT` | `compact_json.formatter.JsonValueKind.DICT` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_FLOAT` | `compact_json.formatter.JsonValueKind.FLOAT` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_INT` | `compact_json.formatter.JsonValueKind.INT` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_LIST` | `compact_json.formatter.JsonValueKind.LIST` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_NULL` | `compact_json.formatter.JsonValueKind.NULL` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_بولين` | `compact_json.formatter.JsonValueKind.BOOLEAN` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_نص` | `compact_json.formatter.JsonValueKind.STRING` | ثابت |
| `كومباكت_جسون_فورماتير_جسون_قيمة_كيند_ونديفينيد` | `compact_json.formatter.JsonValueKind.UNDEFINED` | ثابت |
| `كومباكت_جسون_فورماتير_فورمات_مولتيلين_كومباكت` | `compact_json.formatter.Format.MULTILINE_COMPACT` | ثابت |
| `كومباكت_جسون_فورماتير_فورمات_يكسبانديد` | `compact_json.formatter.Format.EXPANDED` | ثابت |
| `كومباكت_جسون_فورماتير_فورمات_ينلين` | `compact_json.formatter.Format.INLINE` | ثابت |
| `كومباكت_جسون_فورماتير_فورمات_ينلين_تابولار` | `compact_json.formatter.Format.INLINE_TABULAR` | ثابت |
| `كومباكت_جسون_فورماتير_يول_ستيل_CRLF` | `compact_json.formatter.EolStyle.CRLF` | ثابت |
| `كومباكت_جسون_فورماتير_يول_ستيل_LF` | `compact_json.formatter.EolStyle.LF` | ثابت |
