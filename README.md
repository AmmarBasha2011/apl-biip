# مكتبة biip للغة APL

مكتبة biip للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `biip`.

## التثبيت

```
عمار مكتبة تحميل biip
```

أو من داخل مشروعك:

```apl
استورد biip
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `biip`، فلازم تكون متسطبة:

```
pip install biip
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 63، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيب_تشيكسومس_جس_1_بريك_ويغت_تشيك_ديجيت` | `biip.checksums.gs1_price_weight_check_digit` | دالة |
| `بيب_تشيكسومس_جس_1_ستاندارد_تشيك_ديجيت` | `biip.checksums.gs1_standard_check_digit` | دالة |
| `بيب_جتين_جتين` | `biip.gtin.Gtin` | دالة |
| `بيب_جتين_جتين_اس_جتين_12` | `biip.gtin.Gtin.as_gtin_12` | دالة |
| `بيب_جتين_جتين_اس_جتين_13` | `biip.gtin.Gtin.as_gtin_13` | دالة |
| `بيب_جتين_جتين_اس_جتين_14` | `biip.gtin.Gtin.as_gtin_14` | دالة |
| `بيب_جتين_جتين_اس_جتين_8` | `biip.gtin.Gtin.as_gtin_8` | دالة |
| `بيب_جتين_جتين_بارس` | `biip.gtin.Gtin.parse` | دالة |
| `بيب_جتين_جتين_فورمات` | `biip.gtin.GtinFormat` | دالة |
| `بيب_جتين_جتين_ويثاوت_فاريابل_ميسور` | `biip.gtin.Gtin.without_variable_measure` | دالة |
| `بيب_جس_1_ابليكاتيون_يدينتيفيرس_GS_1_ابليكاتيون_يدينتيفير` | `biip.gs1_application_identifiers.GS1ApplicationIdentifier` | دالة |
| `بيب_جس_1_ابليكاتيون_يدينتيفيرس_GS_1_ابليكاتيون_يدينتيفير_يكستراكت` | `biip.gs1_application_identifiers.GS1ApplicationIdentifier.extract` | دالة |
| `بيب_جس_1_بريفيكسيس_GS_18_بريفيكس` | `biip.gs1_prefixes.GS18Prefix` | دالة |
| `بيب_جس_1_بريفيكسيس_GS_18_بريفيكس_يكستراكت` | `biip.gs1_prefixes.GS18Prefix.extract` | دالة |
| `بيب_جس_1_بريفيكسيس_GS_1_بريفيكس` | `biip.gs1_prefixes.GS1Prefix` | دالة |
| `بيب_جس_1_بريفيكسيس_GS_1_بريفيكس_يكستراكت` | `biip.gs1_prefixes.GS1Prefix.extract` | دالة |
| `بيب_جس_1_بريفيكسيس_GS_1_كومباني_بريفيكس` | `biip.gs1_prefixes.GS1CompanyPrefix` | دالة |
| `بيب_جس_1_بريفيكسيس_GS_1_كومباني_بريفيكس_يكستراكت` | `biip.gs1_prefixes.GS1CompanyPrefix.extract` | دالة |
| `بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI` | `biip.gs1_digital_link_uris.GS1DigitalLinkURI` | دالة |
| `بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_اس_جس_1_ميساج` | `biip.gs1_digital_link_uris.GS1DigitalLinkURI.as_gs1_message` | دالة |
| `بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_اس_كانونيكال_وري` | `biip.gs1_digital_link_uris.GS1DigitalLinkURI.as_canonical_uri` | دالة |
| `بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_اس_وري` | `biip.gs1_digital_link_uris.GS1DigitalLinkURI.as_uri` | دالة |
| `بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_بارس` | `biip.gs1_digital_link_uris.GS1DigitalLinkURI.parse` | دالة |
| `بيب_جس_1_ديجيتال_لينك_وريس_GS_1_ديجيتال_لينك_URI_فروم_يليمينت_سترينجس` | `biip.gs1_digital_link_uris.GS1DigitalLinkURI.from_element_strings` | دالة |
| `بيب_جس_1_ميساجيس_GS_1_ميساج` | `biip.gs1_messages.GS1Message` | دالة |
| `بيب_جس_1_ميساجيس_GS_1_ميساج_اس_جس_1_ديجيتال_لينك_وري` | `biip.gs1_messages.GS1Message.as_gs1_digital_link_uri` | دالة |
| `بيب_جس_1_ميساجيس_GS_1_ميساج_اس_هري` | `biip.gs1_messages.GS1Message.as_hri` | دالة |
| `بيب_جس_1_ميساجيس_GS_1_ميساج_بارس` | `biip.gs1_messages.GS1Message.parse` | دالة |
| `بيب_جس_1_ميساجيس_GS_1_ميساج_بارس_هري` | `biip.gs1_messages.GS1Message.parse_hri` | دالة |
| `بيب_جس_1_ميساجيس_GS_1_ميساج_فروم_يليمينت_سترينجس` | `biip.gs1_messages.GS1Message.from_element_strings` | دالة |
| `بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_سترينجس` | `biip.gs1_element_strings.GS1ElementStrings` | دالة |
| `بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_سترينجس_جلب` | `biip.gs1_element_strings.GS1ElementStrings.get` | دالة |
| `بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_سترينجس_صفّي` | `biip.gs1_element_strings.GS1ElementStrings.filter` | دالة |
| `بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص` | `biip.gs1_element_strings.GS1ElementString` | دالة |
| `بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص_اس_هري` | `biip.gs1_element_strings.GS1ElementString.as_hri` | دالة |
| `بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص_بارس` | `biip.gs1_element_strings.GS1ElementString.parse` | دالة |
| `بيب_جس_1_يليمينت_سترينجس_GS_1_يليمينت_نص_يكستراكت` | `biip.gs1_element_strings.GS1ElementString.extract` | دالة |
| `بيب_جلن_جلن` | `biip.gln.Gln` | دالة |
| `بيب_جلن_جلن_اس_جلن` | `biip.gln.Gln.as_gln` | دالة |
| `بيب_جلن_جلن_بارس` | `biip.gln.Gln.parse` | دالة |
| `بيب_ركن_ركن` | `biip.rcn.Rcn` | دالة |
| `بيب_ركن_ركن_ريجيون` | `biip.rcn.RcnRegion` | دالة |
| `بيب_ركن_ركن_ريجيون_جلب_كورينسي_كود` | `biip.rcn.RcnRegion.get_currency_code` | دالة |
| `بيب_ركن_ركن_وساج` | `biip.rcn.RcnUsage` | دالة |
| `بيب_ركن_ركن_ويثاوت_فاريابل_ميسور` | `biip.rcn.Rcn.without_variable_measure` | دالة |
| `بيب_سك_سك` | `biip.sscc.Sscc` | دالة |
| `بيب_سك_سك_اس_هري` | `biip.sscc.Sscc.as_hri` | دالة |
| `بيب_سك_سك_بارس` | `biip.sscc.Sscc.parse` | دالة |
| `بيب_سيمبولوجي_GS_1_سيمبولوجي` | `biip.symbology.GS1Symbology` | دالة |
| `بيب_سيمبولوجي_GS_1_سيمبولوجي_ويث_جتين` | `biip.symbology.GS1Symbology.with_gtin` | دالة |
| `بيب_سيمبولوجي_GS_1_سيمبولوجي_ويث_جس_1_ديجيتال_لينك_وري` | `biip.symbology.GS1Symbology.with_gs1_digital_link_uri` | دالة |
| `بيب_سيمبولوجي_GS_1_سيمبولوجي_ويث_جس_1_ميساجيس` | `biip.symbology.GS1Symbology.with_gs1_messages` | دالة |
| `بيب_سيمبولوجي_ISO_سيمبولوجي` | `biip.symbology.ISOSymbology` | دالة |
| `بيب_سيمبولوجي_سيمبولوجي_يدينتيفير` | `biip.symbology.SymbologyIdentifier` | دالة |
| `بيب_سيمبولوجي_سيمبولوجي_يدينتيفير_يكستراكت` | `biip.symbology.SymbologyIdentifier.extract` | دالة |
| `بيب_وبك_وبك` | `biip.upc.Upc` | دالة |
| `بيب_وبك_وبك_اس_جتين_12` | `biip.upc.Upc.as_gtin_12` | دالة |
| `بيب_وبك_وبك_اس_جتين_13` | `biip.upc.Upc.as_gtin_13` | دالة |
| `بيب_وبك_وبك_اس_جتين_14` | `biip.upc.Upc.as_gtin_14` | دالة |
| `بيب_وبك_وبك_اس_وبك_ا` | `biip.upc.Upc.as_upc_a` | دالة |
| `بيب_وبك_وبك_اس_وبك_ي` | `biip.upc.Upc.as_upc_e` | دالة |
| `بيب_وبك_وبك_بارس` | `biip.upc.Upc.parse` | دالة |
| `بيب_وبك_وبك_فورمات` | `biip.upc.UpcFormat` | دالة |
| `بيب_جتين_TYPE_تشيكينج` | `biip.gtin.TYPE_CHECKING` | ثابت |
| `بيب_جتين_جتين_فورمات_GTIN_12` | `biip.gtin.GtinFormat.GTIN_12` | ثابت |
| `بيب_جتين_جتين_فورمات_GTIN_13` | `biip.gtin.GtinFormat.GTIN_13` | ثابت |
| `بيب_جتين_جتين_فورمات_GTIN_14` | `biip.gtin.GtinFormat.GTIN_14` | ثابت |
| `بيب_جتين_جتين_فورمات_GTIN_8` | `biip.gtin.GtinFormat.GTIN_8` | ثابت |
| `بيب_جس_1_ديجيتال_لينك_وريس_TYPE_تشيكينج` | `biip.gs1_digital_link_uris.TYPE_CHECKING` | ثابت |
| `بيب_جس_1_ميساجيس_TYPE_تشيكينج` | `biip.gs1_messages.TYPE_CHECKING` | ثابت |
| `بيب_جس_1_يليمينت_سترينجس_TYPE_تشيكينج` | `biip.gs1_element_strings.TYPE_CHECKING` | ثابت |
| `بيب_ركن_TYPE_تشيكينج` | `biip.rcn.TYPE_CHECKING` | ثابت |
