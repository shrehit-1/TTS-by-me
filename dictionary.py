"""Dictionary — the bot's Roman Hindi words, in ONE place.

This is the single file to edit when you want to add a default word.

  * WORD_MAP: Roman word -> Devanagari meaning, e.g. "kr": "कर".
    This is what the bot says. Add ONE line here per new word.
  * HINDI_ROMAN_WORDS: every WORD_MAP word is automatically counted as
    Hindi for language detection (built from WORD_MAP below), plus a few
    extra words that only help detection and have no fixed meaning
    (HINDI_EXTRA_WORDS). So adding one line to WORD_MAP is enough —
    the word is detected as Hindi AND spoken with the right meaning.

bot.py and roman_hindi.py both import from here; neither of them keeps
its own copy of the words any more. Edit this file, commit, and the bot
picks it up on the next Render redeploy.
"""

WORD_MAP = {
    # pronouns / people
    "main": "मैं", "mein": "मैं", "tum": "तुम", "tu": "तू", "aap": "आप",
    "hum": "हम", "mera": "मेरा", "meri": "मेरी", "mere": "मेरे",
    "tumhara": "तुम्हारा", "tumhari": "तुम्हारी", "tumhare": "तुम्हारे",
    "aapka": "आपका", "aapki": "आपकी", "hamara": "हमारा", "hamari": "हमारी",
    "mujhe": "मुझे", "tujhe": "तुझे", "usko": "उसको", "isko": "इसको",
    "unko": "उनको", "inko": "इनको", "use": "उसे", "ise": "इसे",
    "bhai": "भाई", "dost": "दोस्त", "yaar": "यार", "arre": "अरे",
    # question words
    "kya": "क्या", "kyu": "क्यों", "kyun": "क्यों", "kyunki": "क्योंकि",
    "kab": "कब", "kahan": "कहाँ", "kaun": "कौन", "kaise": "कैसे",
    "kaisa": "कैसा", "kaisi": "कैसी", "kitna": "कितना", "kitni": "कितनी",
    "kitne": "कितने",
    # verbs / auxiliaries
    "hai": "है", "hain": "हैं", "ho": "हो", "hun": "हूँ", "hoon": "हूँ",
    "tha": "था", "thi": "थी", "the": "थे", "hoga": "होगा", "hogi": "होगी",
    "honge": "होंगे", "kar": "कर", "karo": "करो", "karna": "करना",
    "karta": "करता", "karti": "करती", "karte": "करते",
    "raha": "रहा", "rahi": "रही", "rahe": "रहे", "gaya": "गया",
    "gayi": "गई", "gaye": "गए", "aaya": "आया", "aayi": "आई", "aaye": "आए",
    "chahiye": "चाहिए", "sakta": "सकता", "sakti": "सकती", "sakte": "सकते",
    "bolo": "बोलो", "suno": "सुनो", "dekho": "देखो", "batao": "बताओ",
    "samajh": "समझ", "bata": "बता", "sun": "सुन", "dekh": "देख",
    "khelo": "खेलो", "khelna": "खेलना",
    "kha": "खा", "khao": "खाओ", "khana": "खाना", "khaana": "खाना",
    "ja": "जा", "jao": "जाओ", "jana": "जाना", "aa": "आ", "aao": "आओ",
    "aana": "आना", "so": "सो", "sona": "सोना",
    "uth": "उठ", "utho": "उठो", "chal": "चल", "chalo": "चलो",
    # adjectives / adverbs
    "accha": "अच्छा", "acha": "अच्छा", "achha": "अच्छा", "bura": "बुरा",
    "theek": "ठीक", "sahi": "सही", "galat": "गलत", "bahut": "बहुत",
    "bohot": "बहुत", "zyada": "ज़्यादा", "kam": "कम", "bada": "बड़ा",
    "badi": "बड़ी", "chota": "छोटा", "choti": "छोटी",
    "abhi": "अभी", "phir": "फिर", "fir": "फिर", "jab": "जब", "tab": "तब",
    "aaj": "आज", "kal": "कल", "subah": "सुबह", "shaam": "शाम",
    "raat": "रात", "baat": "बात", "sab": "सब", "kuch": "कुछ",
    "koi": "कोई", "aur": "और", "lekin": "लेकिन", "magar": "मगर",
    "bhi": "भी", "liye": "लिए", "saath": "साथ", "bina": "बिना",
    "baad": "बाद", "pehle": "पहले", "andar": "अंदर", "bahar": "बाहर",
    "upar": "ऊपर", "neeche": "नीचे", "yeh": "ये", "ye": "ये",
    "woh": "वो", "wo": "वो", "yahan": "यहाँ", "wahan": "वहाँ",
    "nahi": "नहीं", "mat": "मत", "bas": "बस", "ek": "एक", "do": "दो",
    "teen": "तीन", "naam": "नाम", "kaam": "काम", "ghar": "घर",
    "paani": "पानी", "paisa": "पैसा", "time": "टाइम", "game": "गेम",
    "song": "सॉन्ग", "gaana": "गाना", "gana": "गाना",
    "school": "स्कूल", "bacha": "बच्चा", "bachi": "बच्ची",
    "ladka": "लड़का", "ladki": "लड़की",
    "aaina": "आईना", "aaiye": "आइए",

    # User's typing style (short forms, from his chats — 2026-11-19).
    # He drops vowels / shortens endings: kr, kro, btao, smjh, thik, hn.
    "hn": "हाँ", "thik": "ठीक", "kro": "करो", "kr": "कर",
    "krna": "करना", "krta": "करता", "krte": "करते",
    "btao": "बताओ", "bta": "बता", "smjh": "समझ",
    "aabhe": "अभी", "abhe": "अभी", "aab": "अब",
    "ese": "ऐसे", "eese": "ऐसे", "aise": "ऐसे", "hi": "ही",
    "mai": "मैं", "rhe": "रहे", "rha": "रहा", "rhi": "रही",
    "jaise": "जैसे", "vaise": "वैसे", "kese": "कैसे",
    "gya": "गया", "gyi": "गई", "gye": "गए",
    "lga": "लगा", "lg": "लग", "lagana": "लगाना",
    "pata": "पता", "pta": "पता", "kb": "कब",
    "dekhna": "देखना", "krne": "करने", "hoga": "होगा",
    # 2026-11-22: "nhi" fell to the phonetic fallback and came out as
    # "ंहि"; "hu" came out as "हु" instead of "हूँ".
    "nhi": "नहीं", "hu": "हूँ",
    "ooye": "ओए", "namaste": "नमस्ते",

    # added by me
    "bsdk": "भोसडीके", "wdym": "व्हाट डू यू मीन", "bkl": "बहन के लोड़े", 
    "h": "है", "kkrh": "क्या कर रहे हो","vhi":"वही", "aacha":"अच्छा","issue":"इश्यू", 
    "aare":"अरे", "arey":"अरे", "bhai":"भाई", "yaar":"यार", "tum":"तुम", "tu":"तू", "aap":"आप", 
    "hum":"हम", "hamari":"हमारी", "hamare":"हमारे", "meri":"मेरी", "mera":"मेरा", "mere":"मेरे", 
    "apni":"अपनी", "apna":"अपना", "apne":"अपने", "mujhe":"मुझे", "mujhse":"मुझसे", "tujhe":"तुझे", 
    "tumhe":"तुम्हें", "kya":"क्या", "kyu":"क्यों", "kyon":"क्यों", "kaise":"कैसे", "kaisa":"कैसा", 
    "kaisi":"कैसी", "kab":"कब", "kahan":"कहाँ", "kidhar":"किधर", "kitna":"कितना", 
    "kitni":"कितनी", "kitne":"कितने", "kaun":"कौन", "kis":"किस", "kisko":"किसको", 
    "kiske":"किसके", "ka":"का", "ki":"की", "ke":"के", "ko":"को", "se":"से", "mein":"में", 
    "me":"में", "par":"पर", "pe":"पे", "tak":"तक", "tk":"तक", "bhi":"भी", "bhe":"भी", "hi":"ही", 
    "aur":"और", "ya":"या", "to":"तो", "toh":"तो", "lekin":"लेकिन", "magar":"मगर", "kyunki":"क्योंकि", 
    "agar":"अगर", "jab":"जब", "tab":"तब", "ab":"अब", "abhi":"अभी", "aaj":"आज", "kal":"कल", 
    "phir":"फिर", "fir":"फिर", "baad":"बाद", "pehle":"पहले", "baaki":"बाकी", "bas":"बस", "bs":"बस", 
    "sirf":"सिर्फ", "sab":"सब", "saare":"सारे", "saari":"सारी", "sabhi":"सभी", "kuch":"कुछ", "koi":"कोई", 
    "kaafi":"काफ़ी", "bahut":"बहुत", "bohot":"बहुत", "zyada":"ज़्यादा", "thoda":"थोड़ा", "thodi":"थोड़ी", "thode":"थोड़े", 
    "kam":"कम", "jyada":"ज़्यादा", "bilkul":"बिल्कुल", "sahi":"सही", "galat":"गलत", "acha":"अच्छा", "achha":"अच्छा", 
    "accha":"अच्छा", "achhi":"अच्छी", "acchi":"अच्छी", "theek":"ठीक", "thik":"ठीक", "hai":"है", "hain":"हैं", 
    "ho":"हो", "hu":"हूँ", "hun":"हूँ", "tha":"था", "thi":"थी", "the":"थे", "hoga":"होगा", "hogi":"होगी",
    "honge":"होंगे", "raha":"रहा", "rahi":"रही", "rahe":"रहे", "kar":"कर", "karo":"करो", "kare":"करे", 
    "karna":"करना", "krna":"करना", "karke":"करके", "kiya":"किया", "kiye":"किए", "bata":"बता", 
    "batao":"बताओ", "batana":"बताना", "btata":"बताता", "batata":"बताता", "batati":"बताती", "samjha":"समझा", 
    "samjhao":"समझाओ", "samajh":"समझ", "samajhne":"समझने", "de":"दे", "dena":"देना", "do":"दो", "le":"ले", 
    "lena":"लेना", "nikal":"निकाल", "nikalo":"निकालो", "nikalke":"निकालकर", "rakh":"रख", "rakhna":"रखना", "rakho":"रखो", 
    "mil":"मिल", "milega":"मिलेगा", "mili":"मिली", "gaya":"गया", "gayi":"गई", "gaye":"गए", "aaya":"आया", 
    "aayi":"आई", "aage":"आगे", "peeche":"पीछे", "upar":"ऊपर", "neeche":"नीचे", "andar":"अंदर", 
    "bahar":"बाहर", "ghar":"घर", "college":"कॉलेज", "padhai":"पढ़ाई", "padhna":"पढ़ना", "likhna":"लिखना", 
    "sikhna":"सीखना", "sikhein":"सीखें", "kaam":"काम", "baat":"बात", "baatein":"बातें", "jaankari":"जानकारी", 
    "sawal":"सवाल", "jawab":"जवाब", "madad":"मदद", "zaroor":"ज़रूर", "shayad":"शायद", "sach":"सच", 
    "maza":"मज़ा", "mast":"मस्त", "badhiya":"बढ़िया", "badiya":"बढ़िया", "dikkat":"दिक्कत", "pareshani":"परेशानी", 
    "samay":"समय", "waqt":"वक़्त", "din":"दिन", "raat":"रात", "subah":"सुबह", "shaam":"शाम", "aajkal":"आजकल", 
    "jitna":"जितना", "jitni":"जितनी", "jitne":"जितने", "jaisa":"जैसा", "jaise":"जैसे", "waise":"वैसे", "aisa":"ऐसा", 
    "aisi":"ऐसी", "aise":"ऐसे", "bina":"बिना", "saath":"साथ", "liye":"लिए", "tarika":"तरीका", "asaan":"आसान", 
    "mushkil":"मुश्किल", "shuru":"शुरू", "lagbhag":"लगभग", "aaspaas":"आसपास", "permission":"परमिशन", "sahmati":"सहमति", 
    "saboot":"सबूत", "ghatna":"घटना", "gambhir":"गंभीर", "vyaktigat":"व्यक्तिगत", "vittiya":"वित्तीय", "suraksha":"सुरक्षा", 
    "pushti":"पुष्टि", "sandigdh":"संदिग्ध", "sanlagna":"संलग्न", "raaz":"राज़", "safar":"सफ़र", "hasil":"हासिल", 
    "istemal":"इस्तेमाल", "laga":"लगा", "clear":"क्लियर"
}

# Words that only help detection (no fixed Devanagari meaning needed).
HINDI_EXTRA_WORDS = {
    "apna",
    "apni",
    "humko",
    "iska",
    "kaha",
    "kahaan",
    "matlab",
    "mujhko",
    "nahin",
    "toh",
    "tumhe",
    "unka",
    "uska",
    "wala",
    "wali",
}

# Everything in WORD_MAP counts as Hindi, plus the extras above.
HINDI_ROMAN_WORDS = set(WORD_MAP) | HINDI_EXTRA_WORDS
