Last updated: 2026-12-05

# مكتبة py_expression_eval للغة APL

مكتبة py_expression_eval للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py_expression_eval`.

## التثبيت

```
عمار مكتبة تحميل py_expression_eval
```

أو من داخل مشروعك:

```apl
استورد py_expression_eval
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `py_expression_eval`، فلازم تكون متسطبة:

```
pip install py-expression-eval
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 62، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_يكسبريسيون_يفال_بارسير` | `py_expression_eval.Parser` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_أضف` | `py_expression_eval.Parser.add` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ألحق` | `py_expression_eval.Parser.append` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_اتاند` | `py_expression_eval.Parser.atand` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ادفونك` | `py_expression_eval.Parser.addfunc` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_اسيند` | `py_expression_eval.Parser.asind` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_اكوسد` | `py_expression_eval.Parser.acosd` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_اند_وبيراتور` | `py_expression_eval.Parser.andOperator` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_بارس` | `py_expression_eval.Parser.parse` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_بو` | `py_expression_eval.Parser.pow` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_بيت` | `py_expression_eval.Parser.pyt` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_تاند` | `py_expression_eval.Parser.tand` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_جريتير_ثان` | `py_expression_eval.Parser.greaterThan` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_جريتير_ثان_يكوال` | `py_expression_eval.Parser.greaterThanEqual` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_خطأ_بارسينج` | `py_expression_eval.Parser.error_parsing` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ديف` | `py_expression_eval.Parser.div` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_رول` | `py_expression_eval.Parser.roll` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_سوب` | `py_expression_eval.Parser.sub` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_سيند` | `py_expression_eval.Parser.sind` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_عشوائي` | `py_expression_eval.Parser.random` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_فاك` | `py_expression_eval.Parser.fac` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_كسور_وبيراتور` | `py_expression_eval.Parser.xorOperator` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_كوسد` | `py_expression_eval.Parser.cosd` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_كونكات` | `py_expression_eval.Parser.concat` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ليس_ثان` | `py_expression_eval.Parser.lessThan` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ليس_ثان_يكوال` | `py_expression_eval.Parser.lessThanEqual` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_مود` | `py_expression_eval.Parser.mod` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_مول` | `py_expression_eval.Parser.mul` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_نوت_وبيراتور` | `py_expression_eval.Parser.notOperator` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_نوت_يكوال` | `py_expression_eval.Parser.notEqual` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_نيج` | `py_expression_eval.Parser.neg` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_بوسيتيف_سيجن` | `py_expression_eval.Parser.isPositiveSign` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_رقم` | `py_expression_eval.Parser.isNumber` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_سيجن` | `py_expression_eval.Parser.isSign` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_فار` | `py_expression_eval.Parser.isVar` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_فاصلة` | `py_expression_eval.Parser.isComma` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_كومينت` | `py_expression_eval.Parser.isComment` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_كونست` | `py_expression_eval.Parser.isConst` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_لوجيكال_نوت` | `py_expression_eval.Parser.isLogicalNot` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_نص` | `py_expression_eval.Parser.isString` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_نيجاتيف_سيجن` | `py_expression_eval.Parser.isNegativeSign` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_وب_1` | `py_expression_eval.Parser.isOp1` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_وب_2` | `py_expression_eval.Parser.isOp2` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_وبيراتور` | `py_expression_eval.Parser.isOperator` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_وهيت` | `py_expression_eval.Parser.isWhite` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_يسار_بارينث` | `py_expression_eval.Parser.isLeftParenth` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_هل_يمين_بارينث` | `py_expression_eval.Parser.isRightParenth` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ور_وبيراتور` | `py_expression_eval.Parser.orOperator` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ونيسكاب` | `py_expression_eval.Parser.unescape` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_يف_فونكتيون` | `py_expression_eval.Parser.ifFunction` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_يفالوات` | `py_expression_eval.Parser.evaluate` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_يكوال` | `py_expression_eval.Parser.equal` | دالة |
| `بي_يكسبريسيون_يفال_بارسير_ين_وبيراتور` | `py_expression_eval.Parser.inOperator` | دالة |
| `بي_يكسبريسيون_يفال_توكين` | `py_expression_eval.Token` | دالة |
| `بي_يكسبريسيون_يفال_توكين_إلى_نص` | `py_expression_eval.Token.toString` | دالة |
| `بي_يكسبريسيون_يفال_يكسبريسيون` | `py_expression_eval.Expression` | دالة |
| `بي_يكسبريسيون_يفال_يكسبريسيون_إلى_نص` | `py_expression_eval.Expression.toString` | دالة |
| `بي_يكسبريسيون_يفال_يكسبريسيون_سوبستيتوت` | `py_expression_eval.Expression.substitute` | دالة |
| `بي_يكسبريسيون_يفال_يكسبريسيون_سيمبليفي` | `py_expression_eval.Expression.simplify` | دالة |
| `بي_يكسبريسيون_يفال_يكسبريسيون_سيمبولس` | `py_expression_eval.Expression.symbols` | دالة |
| `بي_يكسبريسيون_يفال_يكسبريسيون_فاريابليس` | `py_expression_eval.Expression.variables` | دالة |
| `بي_يكسبريسيون_يفال_يكسبريسيون_يفالوات` | `py_expression_eval.Expression.evaluate` | دالة |
| `بي_يكسبريسيون_يفال_TOP1` | `py_expression_eval.TOP1` | ثابت |
| `بي_يكسبريسيون_يفال_TOP2` | `py_expression_eval.TOP2` | ثابت |
| `بي_يكسبريسيون_يفال_TVAR` | `py_expression_eval.TVAR` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_CALL` | `py_expression_eval.Parser.CALL` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_COMMA` | `py_expression_eval.Parser.COMMA` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_SIGN` | `py_expression_eval.Parser.SIGN` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_بريماري` | `py_expression_eval.Parser.PRIMARY` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_ربارين` | `py_expression_eval.Parser.RPAREN` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_فونكتيون` | `py_expression_eval.Parser.FUNCTION` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_لبارين` | `py_expression_eval.Parser.LPAREN` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_نولاري_CALL` | `py_expression_eval.Parser.NULLARY_CALL` | ثابت |
| `بي_يكسبريسيون_يفال_بارسير_وبيراتور` | `py_expression_eval.Parser.OPERATOR` | ثابت |
| `بي_يكسبريسيون_يفال_تفونكال` | `py_expression_eval.TFUNCALL` | ثابت |
| `بي_يكسبريسيون_يفال_تنومبير` | `py_expression_eval.TNUMBER` | ثابت |
