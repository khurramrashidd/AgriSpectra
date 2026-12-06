"""User-interface strings in English (default), Hindi and Urdu.

Add a key to all three languages. Missing Hindi/Urdu keys fall back to English,
and tests/test_i18n.py checks every key used in the code exists here.
"""
from __future__ import annotations

LANGUAGES = {"en": "English", "hi": "हिन्दी", "ur": "اردو"}
RTL_LANGUAGES = {"ur"}

S: dict[str, dict[str, str]] = {
    # ---------------------------------------------------------------- brand / nav
    "app_name": {"en": "AgriSpectra", "hi": "एग्रीस्पेक्ट्रा", "ur": "ایگری اسپیکٹرا"},
    "tagline": {
        "en": "Hyperspectral crop & land-cover intelligence",
        "hi": "हाइपरस्पेक्ट्रल फसल और भूमि-आवरण विश्लेषण",
        "ur": "ہائپر اسپیکٹرل فصل اور زمینی احاطے کا تجزیہ",
    },
    "by_ibtidaa": {"en": "by Ibtidaa Tech", "hi": "इब्तिदा टेक की पेशकश", "ur": "ابتدا ٹیک کی پیشکش"},
    "nav_home": {"en": "Home", "hi": "होम", "ur": "ہوم"},
    "nav_explore": {"en": "Spectral Explorer", "hi": "स्पेक्ट्रल एक्सप्लोरर", "ur": "اسپیکٹرل ایکسپلورر"},
    "nav_train": {"en": "Train & Map", "hi": "ट्रेन और मैप", "ur": "ٹرین اور نقشہ"},
    "nav_compare": {"en": "Compare Models", "hi": "मॉडल तुलना", "ur": "ماڈلز کا موازنہ"},
    "nav_impact": {"en": "SDG Impact", "hi": "SDG प्रभाव", "ur": "SDG اثرات"},
    "nav_about": {"en": "About", "hi": "परिचय", "ur": "تعارف"},
    "footer_rights": {
        "en": "© {year} Ibtidaa Tech · From Beginning to Impact",
        "hi": "© {year} इब्तिदा टेक · शुरुआत से प्रभाव तक",
        "ur": "© {year} ابتدا ٹیک · آغاز سے اثر تک",
    },

    # ---------------------------------------------------------------- sidebar / data
    "sidebar_language": {"en": "Language", "hi": "भाषा", "ur": "زبان"},
    "sidebar_dataset": {"en": "Dataset", "hi": "डेटासेट", "ur": "ڈیٹا سیٹ"},
    "ds_upload": {"en": "Upload your own (.mat)", "hi": "अपनी फ़ाइल अपलोड करें (.mat)", "ur": "اپنی فائل اپ لوڈ کریں (.mat)"},
    "upload_image": {"en": "Hyperspectral image (.mat)", "hi": "हाइपरस्पेक्ट्रल इमेज (.mat)", "ur": "ہائپر اسپیکٹرل تصویر (.mat)"},
    "upload_gt": {"en": "Ground truth (.mat)", "hi": "ग्राउंड ट्रुथ (.mat)", "ur": "گراؤنڈ ٹروتھ (.mat)"},
    "upload_wait": {
        "en": "Upload both files to use your own scene.",
        "hi": "अपना दृश्य इस्तेमाल करने के लिए दोनों फ़ाइलें अपलोड करें।",
        "ur": "اپنا منظر استعمال کرنے کے لیے دونوں فائلیں اپ لوڈ کریں۔",
    },
    "upload_error": {
        "en": "Could not use these files: {err}",
        "hi": "ये फ़ाइलें इस्तेमाल नहीं हो सकीं: {err}",
        "ur": "یہ فائلیں استعمال نہیں ہو سکیں: {err}",
    },
    "loaded_scene": {
        "en": "{name}: {h}×{w} px · {b} bands · {k} classes",
        "hi": "{name}: {h}×{w} पिक्सेल · {b} बैंड · {k} वर्ग",
        "ur": "{name}: {h}×{w} پکسل · {b} بینڈ · {k} زمرے",
    },
    "loading_dataset": {"en": "Loading {name}…", "hi": "{name} लोड हो रहा है…", "ur": "{name} لوڈ ہو رہا ہے…"},
    "no_scene": {
        "en": "Choose a sample dataset or upload your own files in the sidebar to begin.",
        "hi": "शुरू करने के लिए साइडबार में सैंपल डेटासेट चुनें या अपनी फ़ाइलें अपलोड करें।",
        "ur": "شروع کرنے کے لیے سائیڈ بار میں نمونہ ڈیٹا سیٹ منتخب کریں یا اپنی فائلیں اپ لوڈ کریں۔",
    },

    # ---------------------------------------------------------------- weather
    "weather_title": {"en": "Weather & local time", "hi": "मौसम और स्थानीय समय", "ur": "موسم اور مقامی وقت"},
    "use_gps": {"en": "Use my location (GPS)", "hi": "मेरी लोकेशन इस्तेमाल करें (GPS)", "ur": "میری لوکیشن استعمال کریں (GPS)"},
    "gps_waiting": {
        "en": "Waiting for your browser's location permission…",
        "hi": "ब्राउज़र की लोकेशन अनुमति का इंतज़ार…",
        "ur": "براؤزر کی لوکیشن اجازت کا انتظار…",
    },
    "gps_denied": {
        "en": "Location not available ({msg}). Search a city instead.",
        "hi": "लोकेशन नहीं मिली ({msg})। शहर खोजें।",
        "ur": "لوکیشن دستیاب نہیں ({msg})۔ اس کے بجائے شہر تلاش کریں۔",
    },
    "gps_using": {"en": "Using your GPS location", "hi": "आपकी GPS लोकेशन इस्तेमाल हो रही है", "ur": "آپ کی GPS لوکیشن استعمال ہو رہی ہے"},
    "city_search": {"en": "Search a city", "hi": "शहर खोजें", "ur": "شہر تلاش کریں"},
    "city_choose": {"en": "Choose a place", "hi": "जगह चुनें", "ur": "جگہ منتخب کریں"},
    "city_none": {"en": "No place found for '{q}'.", "hi": "'{q}' के लिए कोई जगह नहीं मिली।", "ur": "'{q}' کے لیے کوئی جگہ نہیں ملی۔"},
    "weather_unavailable": {
        "en": "Weather service is unreachable right now. Please try again later.",
        "hi": "मौसम सेवा अभी उपलब्ध नहीं है। कृपया बाद में कोशिश करें।",
        "ur": "موسم کی سروس ابھی دستیاب نہیں۔ براہ کرم بعد میں کوشش کریں۔",
    },
    "feels_like": {"en": "Feels like", "hi": "महसूस", "ur": "محسوس"},
    "humidity": {"en": "Humidity", "hi": "नमी", "ur": "نمی"},
    "wind": {"en": "Wind", "hi": "हवा", "ur": "ہوا"},
    "rain_chance": {"en": "Rain chance", "hi": "बारिश की संभावना", "ur": "بارش کا امکان"},
    "et0": {"en": "Crop water demand (ET₀)", "hi": "फसल जल माँग (ET₀)", "ur": "فصل کی پانی کی ضرورت (ET₀)"},
    "today": {"en": "Today", "hi": "आज", "ur": "آج"},
    "forecast_3day": {"en": "3-day forecast", "hi": "3 दिन का पूर्वानुमान", "ur": "3 دن کی پیش گوئی"},
    "local_time_at": {"en": "Local time at {place}", "hi": "{place} का स्थानीय समय", "ur": "{place} کا مقامی وقت"},
    "your_time": {"en": "Your device time", "hi": "आपके डिवाइस का समय", "ur": "آپ کے آلے کا وقت"},
    "farm_hint_title": {
        "en": "Field-work hint (general guidance)",
        "hi": "खेत के काम का सुझाव (सामान्य मार्गदर्शन)",
        "ur": "کھیت کے کام کا مشورہ (عمومی رہنمائی)",
    },
    "hint_rain": {
        "en": "Rain likely ({p}%) — consider postponing spraying and irrigation.",
        "hi": "बारिश की संभावना ({p}%) — छिड़काव और सिंचाई टालने पर विचार करें।",
        "ur": "بارش کا امکان ({p}%) — اسپرے اور آبپاشی مؤخر کرنے پر غور کریں۔",
    },
    "hint_wind": {
        "en": "Windy ({w} km/h) — spray may drift; wait for calmer hours.",
        "hi": "तेज़ हवा ({w} किमी/घं) — छिड़काव भटक सकता है; शांत समय का इंतज़ार करें।",
        "ur": "تیز ہوا ({w} کلومیٹر/گھنٹہ) — اسپرے بکھر سکتا ہے؛ پرسکون وقت کا انتظار کریں۔",
    },
    "hint_heat": {
        "en": "Very hot ({t}°C) — irrigate early morning or evening to cut water loss.",
        "hi": "बहुत गर्मी ({t}°C) — पानी की बर्बादी कम करने के लिए सुबह जल्दी या शाम को सिंचाई करें।",
        "ur": "شدید گرمی ({t}°C) — پانی کا ضیاع کم کرنے کے لیے صبح سویرے یا شام کو آبپاشی کریں۔",
    },
    "hint_good": {
        "en": "Conditions look suitable for field work today.",
        "hi": "आज खेत के काम के लिए मौसम ठीक लग रहा है।",
        "ur": "آج کھیت کے کام کے لیے موسم مناسب لگ رہا ہے۔",
    },
    "weather_source": {"en": "Weather data: Open-Meteo", "hi": "मौसम डेटा: Open-Meteo", "ur": "موسمی ڈیٹا: Open-Meteo"},
    "wx_clear": {"en": "Clear", "hi": "साफ़", "ur": "صاف"},
    "wx_partly": {"en": "Partly cloudy", "hi": "आंशिक बादल", "ur": "جزوی بادل"},
    "wx_cloudy": {"en": "Cloudy", "hi": "बादल", "ur": "ابر آلود"},
    "wx_fog": {"en": "Fog", "hi": "कोहरा", "ur": "دھند"},
    "wx_drizzle": {"en": "Drizzle", "hi": "बूंदाबांदी", "ur": "بوندا باندی"},
    "wx_rain": {"en": "Rain", "hi": "बारिश", "ur": "بارش"},
    "wx_snow": {"en": "Snow", "hi": "बर्फ़", "ur": "برف"},
    "wx_showers": {"en": "Showers", "hi": "बौछारें", "ur": "بوچھاڑ"},
    "wx_thunder": {"en": "Thunderstorm", "hi": "आंधी-तूफ़ान", "ur": "گرج چمک"},

    # ---------------------------------------------------------------- home
    "home_hero_title": {
        "en": "See what the eye can't — crops and land cover from hyperspectral images",
        "hi": "जो आँख नहीं देख पाती, वह देखें — हाइपरस्पेक्ट्रल इमेज से फसलें और भूमि-आवरण",
        "ur": "وہ دیکھیں جو آنکھ نہیں دیکھ پاتی — ہائپر اسپیکٹرل تصاویر سے فصلیں اور زمینی احاطہ",
    },
    "home_hero_body": {
        "en": "AgriSpectra turns hundreds of spectral bands into crop maps, vegetation health and land-cover statistics. Free and open, for students, researchers and agri-planners.",
        "hi": "एग्रीस्पेक्ट्रा सैकड़ों स्पेक्ट्रल बैंड को फसल नक्शों, वनस्पति स्वास्थ्य और भूमि-आवरण आँकड़ों में बदलता है। मुफ़्त और खुला — छात्रों, शोधकर्ताओं और कृषि योजनाकारों के लिए।",
        "ur": "ایگری اسپیکٹرا سینکڑوں اسپیکٹرل بینڈز کو فصلوں کے نقشوں، نباتات کی صحت اور زمینی احاطے کے اعداد و شمار میں بدلتا ہے۔ مفت اور کھلا — طلبہ، محققین اور زرعی منصوبہ سازوں کے لیے۔",
    },
    "home_how": {"en": "How it works", "hi": "यह कैसे काम करता है", "ur": "یہ کیسے کام کرتا ہے"},
    "step1_t": {"en": "1 · Pick data", "hi": "1 · डेटा चुनें", "ur": "1 · ڈیٹا منتخب کریں"},
    "step1_b": {
        "en": "Use a bundled sample scene or upload your own .mat files.",
        "hi": "साथ दिए गए सैंपल दृश्य इस्तेमाल करें या अपनी .mat फ़ाइलें अपलोड करें।",
        "ur": "ساتھ دیے گئے نمونہ مناظر استعمال کریں یا اپنی .mat فائلیں اپ لوڈ کریں۔",
    },
    "step2_t": {"en": "2 · Explore", "hi": "2 · खोजें", "ur": "2 · جائزہ لیں"},
    "step2_b": {
        "en": "View bands, colour composites, NDVI and spectral signatures.",
        "hi": "बैंड, रंगीन कम्पोज़िट, NDVI और स्पेक्ट्रल सिग्नेचर देखें।",
        "ur": "بینڈز، رنگین کمپوزٹ، NDVI اور اسپیکٹرل دستخط دیکھیں۔",
    },
    "step3_t": {"en": "3 · Classify", "hi": "3 · वर्गीकरण", "ur": "3 · درجہ بندی"},
    "step3_b": {
        "en": "Train ML models and map every pixel to a crop or land-cover class.",
        "hi": "ML मॉडल ट्रेन करें और हर पिक्सेल को फसल या भूमि-आवरण वर्ग में बाँटें।",
        "ur": "ML ماڈل تربیت دیں اور ہر پکسل کو فصل یا زمینی احاطے کے زمرے میں رکھیں۔",
    },
    "step4_t": {"en": "4 · Act", "hi": "4 · उपयोग करें", "ur": "4 · عمل کریں"},
    "step4_b": {
        "en": "Compare models, estimate crop areas and download reports.",
        "hi": "मॉडल की तुलना करें, फसल क्षेत्र का अनुमान लगाएँ और रिपोर्ट डाउनलोड करें।",
        "ur": "ماڈلز کا موازنہ کریں، فصلوں کے رقبے کا اندازہ لگائیں اور رپورٹ ڈاؤن لوڈ کریں۔",
    },
    "open_page": {"en": "Open", "hi": "खोलें", "ur": "کھولیں"},
    "current_dataset": {"en": "Current dataset", "hi": "मौजूदा डेटासेट", "ur": "موجودہ ڈیٹا سیٹ"},
    "sensor": {"en": "Sensor", "hi": "सेंसर", "ur": "سینسر"},
    "location": {"en": "Location", "hi": "स्थान", "ur": "مقام"},
    "year": {"en": "Year", "hi": "वर्ष", "ur": "سال"},
    "pixel_size": {"en": "Pixel size", "hi": "पिक्सेल आकार", "ur": "پکسل کا سائز"},
    "spectral_range": {"en": "Spectral range", "hi": "स्पेक्ट्रल रेंज", "ur": "اسپیکٹرل رینج"},
    "size": {"en": "Size", "hi": "आकार", "ur": "سائز"},
    "bands": {"en": "Bands", "hi": "बैंड", "ur": "بینڈز"},
    "classes": {"en": "Classes", "hi": "वर्ग", "ur": "زمرے"},
    "labeled_px": {"en": "Labelled pixels", "hi": "लेबल वाले पिक्सेल", "ur": "لیبل شدہ پکسل"},
    "what_is_hsi_t": {"en": "What is hyperspectral imaging?", "hi": "हाइपरस्पेक्ट्रल इमेजिंग क्या है?", "ur": "ہائپر اسپیکٹرل امیجنگ کیا ہے؟"},
    "what_is_hsi_b": {
        "en": "A normal photo records 3 colours (red, green, blue). A hyperspectral sensor records 100–200+ narrow bands, from visible light into the infrared. Every material — healthy wheat, stressed maize, wet soil, asphalt — reflects light in its own pattern, called its spectral signature. Machine learning reads these signatures to tell crops and surfaces apart.",
        "hi": "साधारण फ़ोटो 3 रंग (लाल, हरा, नीला) दर्ज करती है। हाइपरस्पेक्ट्रल सेंसर दृश्य प्रकाश से इन्फ्रारेड तक 100–200+ संकरे बैंड दर्ज करता है। हर पदार्थ — स्वस्थ गेहूँ, तनावग्रस्त मक्का, गीली मिट्टी, डामर — प्रकाश को अपने अलग ढंग से परावर्तित करता है, जिसे उसका स्पेक्ट्रल सिग्नेचर कहते हैं। मशीन लर्निंग इन्हीं सिग्नेचर को पढ़कर फसलों और सतहों को अलग पहचानती है।",
        "ur": "عام تصویر 3 رنگ (سرخ، سبز، نیلا) محفوظ کرتی ہے۔ ہائپر اسپیکٹرل سینسر نظر آنے والی روشنی سے انفراریڈ تک 100–200+ باریک بینڈز محفوظ کرتا ہے۔ ہر مادہ — صحت مند گندم، دباؤ زدہ مکئی، گیلی مٹی، تارکول — روشنی کو اپنے منفرد انداز میں منعکس کرتا ہے، جسے اس کا اسپیکٹرل دستخط کہتے ہیں۔ مشین لرننگ انہی دستخطوں کو پڑھ کر فصلوں اور سطحوں میں فرق کرتی ہے۔",
    },
    "sdg_strip": {
        "en": "Aligned with the UN Sustainable Development Goals",
        "hi": "संयुक्त राष्ट्र सतत विकास लक्ष्यों के अनुरूप",
        "ur": "اقوام متحدہ کے پائیدار ترقیاتی اہداف سے ہم آہنگ",
    },

    # ---------------------------------------------------------------- explore
    "explore_title": {"en": "Spectral Explorer", "hi": "स्पेक्ट्रल एक्सप्लोरर", "ur": "اسپیکٹرل ایکسپلورر"},
    "explore_intro": {
        "en": "Look inside the data cube: single bands, colour composites, a vegetation index and the spectral signature of every class.",
        "hi": "डेटा क्यूब के अंदर देखें: एकल बैंड, रंगीन कम्पोज़िट, वनस्पति सूचकांक और हर वर्ग का स्पेक्ट्रल सिग्नेचर।",
        "ur": "ڈیٹا کیوب کے اندر دیکھیں: انفرادی بینڈ، رنگین کمپوزٹ، نباتاتی اشاریہ اور ہر زمرے کا اسپیکٹرل دستخط۔",
    },
    "tab_band": {"en": "Single band", "hi": "एकल बैंड", "ur": "ایک بینڈ"},
    "tab_rgb": {"en": "Colour composite", "hi": "रंगीन कम्पोज़िट", "ur": "رنگین کمپوزٹ"},
    "tab_ndvi": {"en": "NDVI", "hi": "NDVI", "ur": "NDVI"},
    "tab_gt": {"en": "Ground truth", "hi": "ग्राउंड ट्रुथ", "ur": "گراؤنڈ ٹروتھ"},
    "tab_spectra": {"en": "Spectral signatures", "hi": "स्पेक्ट्रल सिग्नेचर", "ur": "اسپیکٹرل دستخط"},
    "tab_pixel": {"en": "Pixel inspector", "hi": "पिक्सेल जाँच", "ur": "پکسل معائنہ"},
    "band_select": {"en": "Band", "hi": "बैंड", "ur": "بینڈ"},
    "rgb_preset": {"en": "Preset", "hi": "प्रीसेट", "ur": "پری سیٹ"},
    "preset_true": {"en": "Natural colour", "hi": "प्राकृतिक रंग", "ur": "قدرتی رنگ"},
    "preset_cir": {
        "en": "Colour infrared (vegetation shows red)",
        "hi": "कलर इन्फ्रारेड (वनस्पति लाल दिखती है)",
        "ur": "رنگین انفراریڈ (نباتات سرخ دکھتی ہیں)",
    },
    "preset_custom": {"en": "Custom", "hi": "कस्टम", "ur": "اپنی مرضی"},
    "red_band": {"en": "Red channel band", "hi": "लाल चैनल बैंड", "ur": "سرخ چینل بینڈ"},
    "green_band": {"en": "Green channel band", "hi": "हरा चैनल बैंड", "ur": "سبز چینل بینڈ"},
    "blue_band": {"en": "Blue channel band", "hi": "नीला चैनल बैंड", "ur": "نیلا چینل بینڈ"},
    "ndvi_explain": {
        "en": "NDVI = (NIR − Red) / (NIR + Red). Above ~0.3 usually means healthy green vegetation; near 0 is bare soil or built-up land; below 0 is often water.",
        "hi": "NDVI = (NIR − Red) / (NIR + Red)। लगभग 0.3 से ऊपर आमतौर पर स्वस्थ हरी वनस्पति; 0 के पास खाली मिट्टी या निर्मित क्षेत्र; 0 से नीचे अक्सर पानी।",
        "ur": "NDVI = (NIR − Red) / (NIR + Red)۔ تقریباً 0.3 سے اوپر عموماً صحت مند سبز نباتات؛ 0 کے قریب خالی مٹی یا تعمیر شدہ زمین؛ 0 سے نیچے اکثر پانی۔",
    },
    "ndvi_nir": {"en": "NIR band", "hi": "NIR बैंड", "ur": "NIR بینڈ"},
    "ndvi_red": {"en": "Red band", "hi": "लाल बैंड", "ur": "سرخ بینڈ"},
    "ndvi_mean": {"en": "Mean NDVI", "hi": "औसत NDVI", "ur": "اوسط NDVI"},
    "veg_cover": {"en": "Vegetation cover (NDVI > 0.3)", "hi": "वनस्पति आवरण (NDVI > 0.3)", "ur": "نباتاتی احاطہ (NDVI > 0.3)"},
    "no_wavelengths": {
        "en": "Band wavelengths are unknown for uploaded data — pick the bands yourself.",
        "hi": "अपलोड किए गए डेटा के बैंड की तरंगदैर्ध्य अज्ञात है — बैंड स्वयं चुनें।",
        "ur": "اپ لوڈ کیے گئے ڈیٹا کے بینڈز کی طول موج نامعلوم ہے — بینڈ خود منتخب کریں۔",
    },
    "class_distribution": {"en": "Labelled pixels per class", "hi": "हर वर्ग में लेबल वाले पिक्सेल", "ur": "ہر زمرے میں لیبل شدہ پکسل"},
    "spectra_classes": {"en": "Classes to plot", "hi": "दिखाने के लिए वर्ग", "ur": "دکھانے کے لیے زمرے"},
    "spectra_std": {"en": "Show ±1 standard deviation", "hi": "±1 मानक विचलन दिखाएँ", "ur": "±1 معیاری انحراف دکھائیں"},
    "spectra_explain": {
        "en": "Each line is the average reflectance of one class across all bands. Where lines separate, those classes are easy to tell apart.",
        "hi": "हर रेखा एक वर्ग का सभी बैंड में औसत परावर्तन है। जहाँ रेखाएँ अलग होती हैं, वहाँ उन वर्गों को पहचानना आसान है।",
        "ur": "ہر لکیر ایک زمرے کا تمام بینڈز میں اوسط انعکاس ہے۔ جہاں لکیریں الگ ہوں، وہاں ان زمروں میں فرق کرنا آسان ہے۔",
    },
    "pixel_row": {"en": "Row", "hi": "पंक्ति", "ur": "قطار"},
    "pixel_col": {"en": "Column", "hi": "स्तंभ", "ur": "کالم"},
    "pixel_label": {
        "en": "Ground-truth class at this pixel: {name}",
        "hi": "इस पिक्सेल का ग्राउंड-ट्रुथ वर्ग: {name}",
        "ur": "اس پکسل کا گراؤنڈ ٹروتھ زمرہ: {name}",
    },
    "unlabeled": {"en": "Unlabelled", "hi": "बिना लेबल", "ur": "بغیر لیبل"},
    "approx_wl_note": {
        "en": "Wavelengths are approximate band centres.",
        "hi": "तरंगदैर्ध्य बैंड केंद्रों के अनुमानित मान हैं।",
        "ur": "طول موج بینڈ مراکز کی تخمینی قدریں ہیں۔",
    },
    "reflectance": {"en": "Reflectance (sensor units)", "hi": "परावर्तन (सेंसर इकाई)", "ur": "انعکاس (سینسر اکائیاں)"},
    "wavelength_nm": {"en": "Wavelength (nm)", "hi": "तरंगदैर्ध्य (nm)", "ur": "طول موج (nm)"},
    "band_index": {"en": "Band index", "hi": "बैंड क्रमांक", "ur": "بینڈ نمبر"},
    "pixels": {"en": "Pixels", "hi": "पिक्सेल", "ur": "پکسل"},

    # ---------------------------------------------------------------- train
    "train_title": {"en": "Train a classifier", "hi": "क्लासिफ़ायर ट्रेन करें", "ur": "کلاسیفائر کی تربیت"},
    "train_intro": {
        "en": "Teach a model to recognise each class from its spectrum, then map the scene.",
        "hi": "मॉडल को हर वर्ग उसके स्पेक्ट्रम से पहचानना सिखाएँ, फिर पूरे दृश्य का नक्शा बनाएँ।",
        "ur": "ماڈل کو ہر زمرہ اس کے اسپیکٹرم سے پہچاننا سکھائیں، پھر منظر کا نقشہ بنائیں۔",
    },
    "model": {"en": "Model", "hi": "मॉडल", "ur": "ماڈل"},
    "k_neighbors": {"en": "Neighbours (k)", "hi": "पड़ोसी (k)", "ur": "پڑوسی (k)"},
    "knn_weights": {"en": "Neighbour weighting", "hi": "पड़ोसी भार", "ur": "پڑوسی وزن"},
    "svm_c": {"en": "C (regularisation)", "hi": "C (रेगुलराइज़ेशन)", "ur": "C (ریگولرائزیشن)"},
    "rf_trees": {"en": "Number of trees", "hi": "पेड़ों की संख्या", "ur": "درختوں کی تعداد"},
    "rf_depth": {"en": "Max depth (0 = unlimited)", "hi": "अधिकतम गहराई (0 = असीमित)", "ur": "زیادہ سے زیادہ گہرائی (0 = لامحدود)"},
    "mlp_hidden": {"en": "Hidden units", "hi": "हिडन यूनिट", "ur": "ہڈن یونٹس"},
    "mlp_iter": {"en": "Max iterations", "hi": "अधिकतम इटरेशन", "ur": "زیادہ سے زیادہ تکرار"},
    "prep_title": {"en": "Preprocessing", "hi": "प्रीप्रोसेसिंग", "ur": "پری پروسیسنگ"},
    "standardize": {"en": "Standardise bands (recommended)", "hi": "बैंड मानकीकृत करें (अनुशंसित)", "ur": "بینڈز معیاری بنائیں (تجویز کردہ)"},
    "use_pca": {"en": "Reduce bands with PCA", "hi": "PCA से बैंड घटाएँ", "ur": "PCA سے بینڈز کم کریں"},
    "pca_n": {"en": "PCA components", "hi": "PCA घटक", "ur": "PCA اجزاء"},
    "split_title": {"en": "Training data", "hi": "ट्रेनिंग डेटा", "ur": "تربیتی ڈیٹا"},
    "train_frac": {
        "en": "Share of labelled pixels used for training",
        "hi": "ट्रेनिंग में इस्तेमाल लेबल पिक्सेल का हिस्सा",
        "ur": "تربیت میں استعمال لیبل شدہ پکسلز کا حصہ",
    },
    "max_train": {
        "en": "Max training pixels (keeps it fast)",
        "hi": "अधिकतम ट्रेनिंग पिक्सेल (गति के लिए)",
        "ur": "زیادہ سے زیادہ تربیتی پکسل (رفتار کے لیے)",
    },
    "seed": {"en": "Random seed", "hi": "रैंडम सीड", "ur": "رینڈم سیڈ"},
    "map_scope": {"en": "Prediction map", "hi": "अनुमान नक्शा", "ur": "پیش گوئی کا نقشہ"},
    "scope_labeled": {"en": "Labelled pixels only (fast)", "hi": "केवल लेबल पिक्सेल (तेज़)", "ur": "صرف لیبل شدہ پکسل (تیز)"},
    "scope_full": {"en": "Whole scene (slower)", "hi": "पूरा दृश्य (धीमा)", "ur": "پورا منظر (سست)"},
    "train_button": {"en": "🚀 Train model", "hi": "🚀 मॉडल ट्रेन करें", "ur": "🚀 ماڈل تربیت دیں"},
    "status_split": {"en": "Splitting data…", "hi": "डेटा बाँटा जा रहा है…", "ur": "ڈیٹا تقسیم ہو رہا ہے…"},
    "status_train": {"en": "Training…", "hi": "ट्रेनिंग…", "ur": "تربیت…"},
    "status_predict": {"en": "Testing…", "hi": "परीक्षण…", "ur": "جانچ…"},
    "status_map": {"en": "Painting the map…", "hi": "नक्शा बन रहा है…", "ur": "نقشہ بن رہا ہے…"},
    "status_done": {"en": "Done", "hi": "पूरा हुआ", "ur": "مکمل"},
    "train_failed": {"en": "Training failed: {err}", "hi": "ट्रेनिंग विफल: {err}", "ur": "تربیت ناکام: {err}"},
    "results_title": {"en": "Results", "hi": "परिणाम", "ur": "نتائج"},
    "oa": {"en": "Overall accuracy", "hi": "कुल सटीकता", "ur": "مجموعی درستگی"},
    "aa": {"en": "Average accuracy", "hi": "औसत सटीकता", "ur": "اوسط درستگی"},
    "kappa": {"en": "Kappa", "hi": "कप्पा", "ur": "کپّا"},
    "f1": {"en": "Macro F1", "hi": "मैक्रो F1", "ur": "میکرو F1"},
    "train_time": {"en": "Training time", "hi": "ट्रेनिंग समय", "ur": "تربیت کا وقت"},
    "random_split_note": {
        "en": "Pixels are split at random, so neighbouring pixels can land in both the training and test sets. Accuracy on a brand-new field is usually lower.",
        "hi": "पिक्सेल रैंडम तरीके से बाँटे जाते हैं, इसलिए पास-पास के पिक्सेल ट्रेनिंग और टेस्ट दोनों में आ सकते हैं। बिल्कुल नए खेत पर सटीकता आमतौर पर कम होती है।",
        "ur": "پکسل بے ترتیب تقسیم ہوتے ہیں، اس لیے قریبی پکسل تربیت اور جانچ دونوں میں آ سکتے ہیں۔ بالکل نئے کھیت پر درستگی عموماً کم ہوتی ہے۔",
    },
    "tab_cm": {"en": "Confusion matrix", "hi": "कन्फ़्यूज़न मैट्रिक्स", "ur": "کنفیوژن میٹرکس"},
    "tab_classes": {"en": "Per-class scores", "hi": "वर्गवार स्कोर", "ur": "زمرہ وار اسکور"},
    "tab_maps": {"en": "Maps", "hi": "नक्शे", "ur": "نقشے"},
    "tab_downloads": {"en": "Downloads", "hi": "डाउनलोड", "ur": "ڈاؤن لوڈ"},
    "normalize_cm": {"en": "Show as row percentages", "hi": "पंक्ति प्रतिशत में दिखाएँ", "ur": "قطار فیصد میں دکھائیں"},
    "actual": {"en": "Actual", "hi": "वास्तविक", "ur": "اصل"},
    "predicted": {"en": "Predicted", "hi": "अनुमानित", "ur": "پیش گوئی"},
    "map_gt": {"en": "Ground truth", "hi": "ग्राउंड ट्रुथ", "ur": "گراؤنڈ ٹروتھ"},
    "map_pred": {"en": "Prediction", "hi": "अनुमान", "ur": "پیش گوئی"},
    "map_err": {"en": "Errors on test pixels", "hi": "टेस्ट पिक्सेल पर त्रुटियाँ", "ur": "جانچ پکسلز پر غلطیاں"},
    "err_legend": {
        "en": "Green = correct, red = wrong, grey = not in test set",
        "hi": "हरा = सही, लाल = गलत, धूसर = टेस्ट में नहीं",
        "ur": "سبز = درست، سرخ = غلط، سرمئی = جانچ میں شامل نہیں",
    },
    "dl_model": {"en": "Model (.pkl)", "hi": "मॉडल (.pkl)", "ur": "ماڈل (.pkl)"},
    "dl_map": {"en": "Prediction map (.png)", "hi": "अनुमान नक्शा (.png)", "ur": "پیش گوئی کا نقشہ (.png)"},
    "dl_csv": {"en": "Metrics (.csv)", "hi": "मेट्रिक्स (.csv)", "ur": "میٹرکس (.csv)"},
    "dl_pdf": {"en": "PDF report (English)", "hi": "PDF रिपोर्ट (अंग्रेज़ी)", "ur": "PDF رپورٹ (انگریزی)"},
    "dl_html": {"en": "HTML report", "hi": "HTML रिपोर्ट", "ur": "HTML رپورٹ"},
    "pkl_note": {
        "en": "The .pkl contains the full pipeline (scaling, PCA, model). Load it with the same scikit-learn version.",
        "hi": ".pkl में पूरी पाइपलाइन (स्केलिंग, PCA, मॉडल) है। इसे उसी scikit-learn संस्करण से लोड करें।",
        "ur": ".pkl میں مکمل پائپ لائن (اسکیلنگ، PCA، ماڈل) ہے۔ اسے اسی scikit-learn ورژن سے لوڈ کریں۔",
    },
    "no_result": {"en": "Train a model to see results here.", "hi": "परिणाम देखने के लिए मॉडल ट्रेन करें।", "ur": "نتائج دیکھنے کے لیے ماڈل تربیت دیں۔"},
    "pca_variance": {"en": "PCA keeps {v}% of the variance", "hi": "PCA {v}% विचरण बनाए रखता है", "ur": "PCA {v}% تغیر برقرار رکھتا ہے"},
    "train_px_info": {
        "en": "Trained on {n_train:,} pixels, tested on {n_test:,}.",
        "hi": "{n_train:,} पिक्सेल पर ट्रेन, {n_test:,} पर टेस्ट।",
        "ur": "{n_train:,} پکسلز پر تربیت، {n_test:,} پر جانچ۔",
    },

    # ---------------------------------------------------------------- compare
    "compare_title": {"en": "Compare models", "hi": "मॉडल की तुलना", "ur": "ماڈلز کا موازنہ"},
    "compare_intro": {
        "en": "Train several models on exactly the same split and see which works best for this scene.",
        "hi": "कई मॉडल को बिल्कुल एक ही विभाजन पर ट्रेन करें और देखें कि इस दृश्य के लिए कौन सबसे अच्छा है।",
        "ur": "کئی ماڈلز کو بالکل ایک ہی تقسیم پر تربیت دیں اور دیکھیں کہ اس منظر کے لیے کون سا بہترین ہے۔",
    },
    "compare_models": {"en": "Models to compare", "hi": "तुलना के लिए मॉडल", "ur": "موازنے کے لیے ماڈلز"},
    "compare_button": {"en": "⚖️ Run comparison", "hi": "⚖️ तुलना चलाएँ", "ur": "⚖️ موازنہ چلائیں"},
    "compare_running": {"en": "Training {name} ({i}/{n})…", "hi": "{name} ट्रेन हो रहा है ({i}/{n})…", "ur": "{name} کی تربیت ({i}/{n})…"},
    "compare_need_two": {"en": "Pick at least two models.", "hi": "कम से कम दो मॉडल चुनें।", "ur": "کم از کم دو ماڈل منتخب کریں۔"},
    "compare_best": {
        "en": "Best: {name} with {oa}% overall accuracy",
        "hi": "सर्वश्रेष्ठ: {name}, कुल सटीकता {oa}%",
        "ur": "بہترین: {name}، مجموعی درستگی {oa}%",
    },
    "compare_chart_acc": {"en": "Accuracy scores", "hi": "सटीकता स्कोर", "ur": "درستگی کے اسکور"},
    "compare_chart_time": {"en": "Time (seconds)", "hi": "समय (सेकंड)", "ur": "وقت (سیکنڈ)"},
    "compare_maps": {"en": "Prediction maps", "hi": "अनुमान नक्शे", "ur": "پیش گوئی کے نقشے"},
    "no_compare": {"en": "Run a comparison to see results here.", "hi": "परिणाम देखने के लिए तुलना चलाएँ।", "ur": "نتائج دیکھنے کے لیے موازنہ چلائیں۔"},
    "compare_defaults_note": {
        "en": "Each model uses sensible defaults; tune a single model in detail on the Train & Map page.",
        "hi": "हर मॉडल उचित डिफ़ॉल्ट सेटिंग इस्तेमाल करता है; किसी एक मॉडल को विस्तार से ट्रेन और मैप पेज पर ट्यून करें।",
        "ur": "ہر ماڈل مناسب ڈیفالٹ سیٹنگز استعمال کرتا ہے؛ کسی ایک ماڈل کو تفصیل سے ٹرین اور نقشہ صفحے پر ٹیون کریں۔",
    },

    # ---------------------------------------------------------------- impact
    "impact_title": {"en": "SDG impact", "hi": "SDG प्रभाव", "ur": "SDG اثرات"},
    "impact_intro": {
        "en": "How hyperspectral analysis supports the UN Sustainable Development Goals.",
        "hi": "हाइपरस्पेक्ट्रल विश्लेषण संयुक्त राष्ट्र सतत विकास लक्ष्यों में कैसे मदद करता है।",
        "ur": "ہائپر اسپیکٹرل تجزیہ اقوام متحدہ کے پائیدار ترقیاتی اہداف میں کیسے مدد کرتا ہے۔",
    },
    "core_goals": {"en": "Core goals", "hi": "मुख्य लक्ष्य", "ur": "بنیادی اہداف"},
    "supporting_goals": {"en": "Supporting goals", "hi": "सहायक लक्ष्य", "ur": "معاون اہداف"},
    "sdg2_t": {"en": "Zero Hunger", "hi": "शून्य भुखमरी", "ur": "بھوک کا خاتمہ"},
    "sdg2_b": {
        "en": "Crop-type maps and area estimates feed yield forecasts, crop insurance and food-security planning.",
        "hi": "फसल-प्रकार नक्शे और क्षेत्र अनुमान उपज पूर्वानुमान, फसल बीमा और खाद्य-सुरक्षा योजना में काम आते हैं।",
        "ur": "فصل کی اقسام کے نقشے اور رقبے کے تخمینے پیداوار کی پیش گوئی، فصل بیمہ اور غذائی تحفظ کی منصوبہ بندی میں کام آتے ہیں۔",
    },
    "sdg13_t": {"en": "Climate Action", "hi": "जलवायु कार्रवाई", "ur": "موسمیاتی اقدام"},
    "sdg13_b": {
        "en": "Repeated vegetation and land-cover maps reveal drought stress, crop shifts and land change over time.",
        "hi": "बार-बार बने वनस्पति और भूमि-आवरण नक्शे सूखे का तनाव, फसल बदलाव और समय के साथ भूमि परिवर्तन दिखाते हैं।",
        "ur": "بار بار بننے والے نباتاتی اور زمینی احاطے کے نقشے خشک سالی کا دباؤ، فصلوں کی تبدیلی اور وقت کے ساتھ زمینی تبدیلی ظاہر کرتے ہیں۔",
    },
    "sdg15_t": {"en": "Life on Land", "hi": "स्थलीय जीवन", "ur": "خشکی پر زندگی"},
    "sdg15_b": {
        "en": "Separating woods, pasture, fallow and bare soil helps track land degradation and protect ecosystems.",
        "hi": "जंगल, चरागाह, परती और खाली मिट्टी को अलग पहचानना भूमि क्षरण पर नज़र रखने और पारिस्थितिकी तंत्र बचाने में मदद करता है।",
        "ur": "جنگل، چراگاہ، پڑتی اور خالی مٹی میں فرق کرنا زمینی انحطاط پر نظر رکھنے اور ماحولیاتی نظام کے تحفظ میں مدد دیتا ہے۔",
    },
    "sdg9_t": {"en": "Industry, Innovation & Infrastructure", "hi": "उद्योग, नवाचार और बुनियादी ढाँचा", "ur": "صنعت، جدت اور بنیادی ڈھانچہ"},
    "sdg9_b": {
        "en": "A free, open tool lowers the barrier to remote-sensing research for students and small agri-tech teams.",
        "hi": "एक मुफ़्त, खुला टूल छात्रों और छोटी एग्री-टेक टीमों के लिए रिमोट-सेंसिंग शोध की बाधा कम करता है।",
        "ur": "ایک مفت، کھلا ٹول طلبہ اور چھوٹی زرعی ٹیک ٹیموں کے لیے ریموٹ سینسنگ تحقیق کی رکاوٹ کم کرتا ہے۔",
    },
    "sdg11_t": {"en": "Sustainable Cities & Communities", "hi": "टिकाऊ शहर और समुदाय", "ur": "پائیدار شہر اور برادریاں"},
    "sdg11_b": {
        "en": "Urban scenes like Pavia map roofs, asphalt, soil and green space for planning cooler, greener cities.",
        "hi": "पाविया जैसे शहरी दृश्य छतों, डामर, मिट्टी और हरित क्षेत्र का नक्शा बनाते हैं, जिससे ठंडे और हरे-भरे शहरों की योजना बनती है।",
        "ur": "پاویا جیسے شہری مناظر چھتوں، تارکول، مٹی اور سبز جگہوں کا نقشہ بناتے ہیں، جس سے ٹھنڈے اور سرسبز شہروں کی منصوبہ بندی ہوتی ہے۔",
    },
    "scene_indicators": {"en": "Indicators for the current scene", "hi": "मौजूदा दृश्य के संकेतक", "ur": "موجودہ منظر کے اشاریے"},
    "indicator_note": {
        "en": "Indicative numbers from this scene, for learning and planning — not an official survey.",
        "hi": "इस दृश्य से सांकेतिक आँकड़े, सीखने और योजना के लिए — आधिकारिक सर्वेक्षण नहीं।",
        "ur": "اس منظر سے اشاراتی اعداد، سیکھنے اور منصوبہ بندی کے لیے — سرکاری سروے نہیں۔",
    },
    "area_from": {"en": "Area by class from", "hi": "वर्गवार क्षेत्र का स्रोत", "ur": "زمرہ وار رقبے کا ماخذ"},
    "area_source_gt": {"en": "Ground truth", "hi": "ग्राउंड ट्रुथ", "ur": "گراؤنڈ ٹروتھ"},
    "area_source_pred": {"en": "Latest prediction map", "hi": "नवीनतम अनुमान नक्शा", "ur": "تازہ ترین پیش گوئی نقشہ"},
    "gsd_input": {"en": "Pixel size (metres)", "hi": "पिक्सेल आकार (मीटर)", "ur": "پکسل کا سائز (میٹر)"},
    "total_area": {"en": "Total mapped area", "hi": "कुल मैप किया गया क्षेत्र", "ur": "کل نقشہ شدہ رقبہ"},
    "dataset_sdgs": {"en": "This dataset is most relevant to", "hi": "यह डेटासेट इनसे सबसे अधिक जुड़ा है", "ur": "یہ ڈیٹا سیٹ سب سے زیادہ ان سے متعلق ہے"},
    "area_chart": {"en": "Area by class (hectares)", "hi": "वर्गवार क्षेत्र (हेक्टेयर)", "ur": "زمرہ وار رقبہ (ہیکٹر)"},

    # ---------------------------------------------------------------- about
    "about_title": {"en": "About AgriSpectra", "hi": "एग्रीस्पेक्ट्रा के बारे में", "ur": "ایگری اسپیکٹرا کے بارے میں"},
    "about_app": {
        "en": "AgriSpectra is the next version of the Hyperspectral Image Analysis Dashboard, rebuilt under Ibtidaa Tech with more models, a spectral explorer, model comparison, reports, live weather and three languages.",
        "hi": "एग्रीस्पेक्ट्रा, हाइपरस्पेक्ट्रल इमेज एनालिसिस डैशबोर्ड का अगला संस्करण है, जिसे इब्तिदा टेक के तहत ज़्यादा मॉडल, स्पेक्ट्रल एक्सप्लोरर, मॉडल तुलना, रिपोर्ट, लाइव मौसम और तीन भाषाओं के साथ नए सिरे से बनाया गया है।",
        "ur": "ایگری اسپیکٹرا، ہائپر اسپیکٹرل امیج اینالیسس ڈیش بورڈ کا اگلا ورژن ہے، جسے ابتدا ٹیک کے تحت مزید ماڈلز، اسپیکٹرل ایکسپلورر، ماڈلز کے موازنے، رپورٹس، براہ راست موسم اور تین زبانوں کے ساتھ نئے سرے سے بنایا گیا ہے۔",
    },
    "about_company": {
        "en": "Ibtidaa Tech is an MSME (Udyam) registered startup by Khurram Rashid, building useful everyday apps. From Beginning to Impact.",
        "hi": "इब्तिदा टेक, ख़ुर्रम राशिद का MSME (उद्यम) पंजीकृत स्टार्टअप है, जो रोज़मर्रा के उपयोगी ऐप बनाता है। शुरुआत से प्रभाव तक।",
        "ur": "ابتدا ٹیک، خرم راشد کا MSME (اُدیم) رجسٹرڈ اسٹارٹ اپ ہے، جو روزمرہ کی مفید ایپس بناتا ہے۔ آغاز سے اثر تک۔",
    },
    "contact": {"en": "Contact", "hi": "संपर्क", "ur": "رابطہ"},
    "data_credits": {"en": "Data credits", "hi": "डेटा श्रेय", "ur": "ڈیٹا کا اعتراف"},
    "data_credits_body": {
        "en": "Sample scenes are public hyperspectral benchmark datasets, distributed by the Computational Intelligence Group (GIC), University of the Basque Country.",
        "hi": "सैंपल दृश्य सार्वजनिक हाइपरस्पेक्ट्रल बेंचमार्क डेटासेट हैं, जिन्हें बास्क कंट्री विश्वविद्यालय का कम्प्यूटेशनल इंटेलिजेंस ग्रुप (GIC) उपलब्ध कराता है।",
        "ur": "نمونہ مناظر عوامی ہائپر اسپیکٹرل بینچ مارک ڈیٹا سیٹس ہیں، جو باسک کنٹری یونیورسٹی کا کمپیوٹیشنل انٹیلیجنس گروپ (GIC) فراہم کرتا ہے۔",
    },
    "privacy_t": {"en": "Privacy", "hi": "गोपनीयता", "ur": "رازداری"},
    "privacy_b": {
        "en": "Uploaded files are processed in memory for your session only and are not stored. If you allow location, your coordinates are sent only to Open-Meteo (weather) and BigDataCloud (place name).",
        "hi": "अपलोड की गई फ़ाइलें केवल आपके सत्र के लिए मेमोरी में प्रोसेस होती हैं और सहेजी नहीं जातीं। लोकेशन की अनुमति देने पर आपके निर्देशांक केवल Open-Meteo (मौसम) और BigDataCloud (जगह का नाम) को भेजे जाते हैं।",
        "ur": "اپ لوڈ کی گئی فائلیں صرف آپ کے سیشن کے لیے میموری میں پروسیس ہوتی ہیں اور محفوظ نہیں کی جاتیں۔ لوکیشن کی اجازت دینے پر آپ کے نقاط صرف Open-Meteo (موسم) اور BigDataCloud (جگہ کا نام) کو بھیجے جاتے ہیں۔",
    },
    "whats_new": {"en": "What's new in this version", "hi": "इस संस्करण में नया", "ur": "اس ورژن میں نیا"},
    "new_1": {
        "en": "Three bundled sample scenes — no downloads needed",
        "hi": "तीन सैंपल दृश्य साथ में — कोई डाउनलोड ज़रूरी नहीं",
        "ur": "تین نمونہ مناظر ساتھ — کوئی ڈاؤن لوڈ ضروری نہیں",
    },
    "new_2": {
        "en": "Five models (kNN, Naive Bayes, SVM, Random Forest, MLP) with side-by-side comparison",
        "hi": "पाँच मॉडल (kNN, नेव बेज़, SVM, रैंडम फ़ॉरेस्ट, MLP) और साथ-साथ तुलना",
        "ur": "پانچ ماڈلز (kNN، نیو بیز، SVM، رینڈم فاریسٹ، MLP) اور ساتھ ساتھ موازنہ",
    },
    "new_3": {
        "en": "Spectral explorer: colour composites, NDVI, class signatures, pixel inspector",
        "hi": "स्पेक्ट्रल एक्सप्लोरर: रंगीन कम्पोज़िट, NDVI, वर्ग सिग्नेचर, पिक्सेल जाँच",
        "ur": "اسپیکٹرل ایکسپلورر: رنگین کمپوزٹ، NDVI، زمرہ دستخط، پکسل معائنہ",
    },
    "new_4": {
        "en": "Fairer evaluation: PCA and scaling fitted on training pixels only; OA, AA and Kappa reported",
        "hi": "बेहतर मूल्यांकन: PCA और स्केलिंग केवल ट्रेनिंग पिक्सेल पर; OA, AA और कप्पा रिपोर्ट",
        "ur": "منصفانہ جانچ: PCA اور اسکیلنگ صرف تربیتی پکسلز پر؛ OA، AA اور کپّا رپورٹ",
    },
    "new_5": {
        "en": "PDF, HTML, CSV and PNG downloads; results stay on screen while you explore",
        "hi": "PDF, HTML, CSV और PNG डाउनलोड; खोजते समय परिणाम स्क्रीन पर बने रहते हैं",
        "ur": "PDF، HTML، CSV اور PNG ڈاؤن لوڈ؛ جائزہ لیتے وقت نتائج اسکرین پر رہتے ہیں",
    },
    "new_6": {
        "en": "Live weather, crop-water demand and local time by GPS or city; English, Hindi and Urdu",
        "hi": "GPS या शहर से लाइव मौसम, फसल जल माँग और स्थानीय समय; अंग्रेज़ी, हिन्दी और उर्दू",
        "ur": "GPS یا شہر سے براہ راست موسم، فصل کی پانی کی ضرورت اور مقامی وقت؛ انگریزی، ہندی اور اردو",
    },
    "version": {"en": "Version", "hi": "संस्करण", "ur": "ورژن"},
    "previous_app": {"en": "Previous app", "hi": "पिछला ऐप", "ur": "پچھلی ایپ"},
    "developer": {"en": "Developer", "hi": "डेवलपर", "ur": "ڈویلپر"},
}


def translate(key: str, lang: str = "en", **kwargs) -> str:
    entry = S.get(key)
    if entry is None:
        text = key
    else:
        text = entry.get(lang) or entry.get("en") or key
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, ValueError, IndexError):
            return entry.get("en", key).format(**kwargs) if entry else text
    return text
