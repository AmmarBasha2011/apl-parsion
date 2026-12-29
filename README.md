Last updated: 2026-12-07

# مكتبة parsion للغة APL

مكتبة parsion للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `parsion`.

## التثبيت

```
عمار مكتبة تحميل parsion
```

أو من داخل مشروعك:

```apl
استورد parsion
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `parsion`، فلازم تكون متسطبة:

```
pip install parsion
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 39، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بارسيون_بارسيجين_بارسيون_FSM` | `parsion.parsegen.ParsionFSM` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_جرامار_رول` | `parsion.parsegen.ParsionFSMGrammarRule` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_جرامار_رول_جلب` | `parsion.parsegen.ParsionFSMGrammarRule.get` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_جرامار_رول_يكسبورت` | `parsion.parsegen.ParsionFSMGrammarRule.export` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_حالة` | `parsion.parsegen.ParsionFSMState` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_حالة_التالي_سيمس` | `parsion.parsegen.ParsionFSMState.next_syms` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_حالة_خذ` | `parsion.parsegen.ParsionFSMState.take` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_حالة_ريدوكتيونس` | `parsion.parsegen.ParsionFSMState.reductions` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_عنصر` | `parsion.parsegen.ParsionFSMItem` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_عنصر_جلب_التالي` | `parsion.parsegen.ParsionFSMItem.get_next` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_عنصر_خذ` | `parsion.parsegen.ParsionFSMItem.take` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_عنصر_ميرج` | `parsion.parsegen.ParsionFSMItem.merge` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_عنصر_هل_كومبليت` | `parsion.parsegen.ParsionFSMItem.is_complete` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_عنصر_هل_ميرجابل` | `parsion.parsegen.ParsionFSMItem.is_mergable` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_ميرج_خطأ` | `parsion.parsegen.ParsionFSMMergeError` | دالة |
| `بارسيون_بارسيجين_بارسيون_FSM_يكسبورت` | `parsion.parsegen.ParsionFSM.export` | دالة |
| `بارسيون_بارسير_بارسيون_بارسير` | `parsion.parser.ParsionParser` | دالة |
| `بارسيون_بارسير_بارسيون_بارسير_بارس` | `parsion.parser.ParsionParser.parse` | دالة |
| `بارسيون_بارسير_بارسيون_ستاك_عنصر` | `parsion.parser.ParsionStackItem` | دالة |
| `بارسيون_بارسير_بارسيون_كويوي_عنصر` | `parsion.parser.ParsionQueueItem` | دالة |
| `بارسيون_سيلف_تشيك_شغّل_سيلف_تشيك` | `parsion.self_check.run_self_check` | دالة |
| `بارسيون_كور_بارسيون` | `parsion.core.Parsion` | دالة |
| `بارسيون_كور_بارسيون_أساس` | `parsion.core.ParsionBase` | دالة |
| `بارسيون_كور_بارسيون_أساس_افتراضي_خطأ` | `parsion.core.ParsionBase.default_error` | دالة |
| `بارسيون_كور_بارسيون_أساس_بارس` | `parsion.core.ParsionBase.parse` | دالة |
| `بارسيون_كور_بارسيون_أساس_ينتري` | `parsion.core.ParsionBase.entry` | دالة |
| `بارسيون_كور_بارسيون_ستاتيك` | `parsion.core.ParsionStatic` | دالة |
| `بارسيون_ليكس_بارسيون_توكين` | `parsion.lex.ParsionToken` | دالة |
| `بارسيون_ليكس_بارسيون_ليكسير` | `parsion.lex.ParsionLexer` | دالة |
| `بارسيون_ليكس_بارسيون_ليكسير_التالي_توكين` | `parsion.lex.ParsionLexer.next_token` | دالة |
| `بارسيون_ليكس_بارسيون_ليكسير_توكينيز` | `parsion.lex.ParsionLexer.tokenize` | دالة |
| `بارسيون_ليكس_بارسيون_ليكسير_جلب_توكين_ضبط` | `parsion.lex.ParsionLexer.get_token_set` | دالة |
| `بارسيون_ليكس_بارسيون_ليكسير_خطأ` | `parsion.lex.ParsionLexerError` | دالة |
| `بارسيون_ليكس_بارسيون_نهاية_توكين` | `parsion.lex.ParsionEndToken` | دالة |
| `بارسيون_يكسيبتيونس_بارسيون_استثناء` | `parsion.exceptions.ParsionException` | دالة |
| `بارسيون_يكسيبتيونس_بارسيون_بارس_خطأ` | `parsion.exceptions.ParsionParseError` | دالة |
| `بارسيون_يكسيبتيونس_بارسيون_جينيراتور_خطأ` | `parsion.exceptions.ParsionGeneratorError` | دالة |
| `بارسيون_يكسيبتيونس_بارسيون_سيلف_تشيك_خطأ` | `parsion.exceptions.ParsionSelfCheckError` | دالة |
| `بارسيون_يكسيبتيونس_بارسيون_ينتيرنال_خطأ` | `parsion.exceptions.ParsionInternalError` | دالة |
| `بارسيون_كور_بارسيون_أساس_SELF_CHECK` | `parsion.core.ParsionBase.SELF_CHECK` | ثابت |
