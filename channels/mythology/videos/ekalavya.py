"""Mythology video 30 (Hindi only; owner, 3 Dec 2026: "Another any interesting engaging story please not only unknown
you can popular or know ones to but should be interesting engaging"). Ekalavya: a well-known story told with its
most vivid true details (the clay image of the guru, seven arrows in a barking dog's mouth, the thumb "with a cheerful
face") and the text's own judgement ("these cruel words"), ending on a real debate: was Drona right? Every step is
said plainly for a child. Names: Ekalavya, Drona, Arjuna.

Facts (Mahabharata, Adi Parva, Ganguli 1884; Wikisource scan pp. 425-427, the section headed CXXXIII there,
numbered 134 in some editions):
- Ekalavya, "son of Hiranya-dhanu, king of the Nishadas", came to Drona; Drona "accepted not the prince as his
  pupil in archery, seeing that he was a Nishada, who might (in time) excell all his high-born pupils."
- He touched Drona's feet, went into the forest, made "a clay image of Drona", worshipped it "as if it were his real
  preceptor" and practised before it.
- The princes' dog, wandering, came upon him and barked; "the Nishada prince ... struck seven arrows into its mouth
  (before it could shut it)"; the dog came back to the Pandavas.
- Arjuna to Drona: "Thou hadst lovingly told me ... that no pupil of thine should be equal to me. Why then is there
  a pupil of thine ... superior to me?"
- Drona went with Arjuna; Ekalavya touched his feet; Drona: "If ... thou art really my pupil, give me then my fee";
  Ekalavya: there is nothing "which I may not give"; Drona: "I should like then to have the thumb of thy right hand."
- "Hearing these cruel words of Drona ... Ekalavya ... with a cheerful face and an unafflicted heart, cut off without
  ado his thumb"; afterwards "he had lost his former lightness of hand"; "And Arjuna at this became happy, the fever
  (of jealousy) having left him."
- Not used (could not be checked against the text today): Krishna's later remark about Ekalavya.
Respect: no blood or wound is shown; the thumb is an offering of light on a leaf.
"""
from channel import ASSETS_ROOT, MUSIC, NARRATORS, NARRATOR_LABEL, REVEAL_GAP, TAIL  # noqa: F401

KIND = "justice / guru and student"
SOURCE_TEXT = "Mahabharata, Adi Parva (Ganguli 133/134)"

G = REVEAL_GAP
SCRIPTS = {   # one short, whole sentence per line, so every sentence gets its own take and a real pause after it
    "hi": [
        dict(id="e01", text="एक लड़के ने भौंकते कुत्ते के मुँह में सात तीर भरे, पर उसे खरोंच तक नहीं आई।"),
        dict(id="e02", text="पर इतनी तीरंदाज़ी, उसे सिखाई किसने?", gap=G),
        dict(id="e03", text="उस लड़के का नाम था एकलव्य, जंगल के निषाद राजा का बेटा।"),
        dict(id="e04", text="वो धनुष चलाना सीखने, गुरु द्रोणाचार्य के पास गया।"),
        dict(id="e05", text="द्रोण उस समय, अर्जुन और बाकी राजकुमारों को सिखाते थे।"),
        dict(id="e06", text="पर द्रोण ने एकलव्य को, शिष्य बनाने से मना कर दिया।"),
        dict(id="e07", text="महाभारत कहती है, उन्हें डर था कि ये लड़का, उनके राजकुमारों से आगे निकल जाएगा।", gap=G),
        dict(id="e08", text="एकलव्य ने हार नहीं मानी।"),
        dict(id="e09", text="उसने जंगल में, मिट्टी से द्रोण की एक मूर्ति बनाई।"),
        dict(id="e10", text="और उसी मूर्ति को गुरु मानकर, रोज़ अकेले अभ्यास करने लगा।", gap=G),
        dict(id="e11", text="एक दिन राजकुमार जंगल में आए, और उनका कुत्ता एकलव्य को देखकर भौंकने लगा।"),
        dict(id="e12", text="कुत्ते का मुँह बंद होने से पहले, एकलव्य ने उसमें सात तीर भर दिए।", gap=G),
        dict(id="e13", text="कुत्ता तीरों से भरा मुँह लेकर, राजकुमारों के पास लौटा।"),
        dict(id="e14", text="अर्जुन हैरान रह गया: ये कौन है, जो मुझसे भी अच्छा तीर चलाता है?", gap=G),
        dict(id="e15", text="अर्जुन गुरु से बोला: आपने कहा था, आपका कोई शिष्य मेरे बराबर नहीं होगा!", gap=G),
        dict(id="e16", text="द्रोण, अर्जुन को लेकर एकलव्य के पास पहुँचे।"),
        dict(id="e17", text="एकलव्य ने गुरु को देखते ही, उनके पैर छू लिए।"),
        dict(id="e18", text="द्रोण बोले: अगर तुम मेरे शिष्य हो, तो गुरु दक्षिणा दो, यानी गुरु की फीस।"),
        dict(id="e19", text="एकलव्य बोला: गुरुदेव, आप जो माँगेंगे, मैं दूँगा।", gap=G),
        dict(id="e20", text="सोचिए, द्रोण ने क्या माँगा होगा?", gap=0.9),
        dict(id="e21", text="द्रोण बोले: मुझे तुम्हारे दाएँ हाथ का अँगूठा चाहिए।", gap=G),
        dict(id="e22", text="बिना अँगूठे के, कोई भी धनुष ठीक से नहीं चला सकता।"),
        dict(id="e23", text="पर एकलव्य ने मुस्कुराते हुए, अपना अँगूठा काटकर गुरु को दे दिया।", gap=G),
        dict(id="e24", text="उसके बाद, उसके तीरों में पहले जैसी फुर्ती नहीं रही।"),
        dict(id="e25", text="और महाभारत लिखती है, अर्जुन की जलन खत्म हो गई, और वो खुश हो गया।", gap=G),
        dict(id="e26", text="पर खुद महाभारत, द्रोण के उन शब्दों को निर्दयी कहती है।", gap=G),
        dict(id="e27", text="तो बताओ, द्रोण ने सही किया, या एकलव्य के साथ नाइंसाफ़ी हुई? कमेंट में बताओ।"),
    ],
}

_SOURCES = ["Mahabharata, Adi Parva (Ganguli tr., section 133/134)"]
METADATA = {
    "hi": dict(
        title="Kutte ke munh mein 7 teer, aur kharonch tak nahi?",
        caption="Ek ladke ne bhaunkte kutte ke munh mein 7 teer bhar diye, aur kutte ko kharonch tak nahi aayi 😳\n\n"
                "Ekalavya ko Guru Drona ne shishya banane se mana kar diya. Usne mitti ki moorti ko guru maankar khud "
                "seekha, aur Arjun se bhi aage nikal gaya. Phir Drona ne guru dakshina mein uska daayan angootha maang "
                "liya. Mahabharat khud Drona ke un shabdon ko 'nirdayi' kehti hai.\n\n"
                "Drona ne sahi kiya ya Ekalavya ke saath nainsaafi hui? Comment mein batao 👇",
        yt_title="Kutte Ke Munh Mein 7 Teer! Ekalavya Ka Angootha | Drona Sahi The Ya Galat? 😳",
        yt_description="Nishad raja ka beta Ekalavya, Guru Dronacharya se dhanush seekhne gaya, par Drona ne mana kar "
                       "diya: Mahabharat kehti hai, unhe dar tha ki yeh ladka unke rajkumaron se aage nikal jaayega. "
                       "Ekalavya ne jungle mein mitti se Drona ki moorti banayi aur use guru maankar roz abhyaas kiya. "
                       "Ek din usne bhaunkte kutte ke munh mein, munh band hone se pehle, saat teer bhar diye. Arjun "
                       "hairaan reh gaya aur guru se bola: aapne kaha tha koi shishya mere barabar nahi hoga! Drona ne "
                       "guru dakshina mein Ekalavya ka daayan angootha maanga, aur Ekalavya ne muskurate hue de diya. "
                       "Mahabharat likhti hai, Arjun ki jalan khatam ho gayi, par Drona ke shabdon ko 'nirdayi' bhi "
                       "kehti hai.",
        hashtags=["#ekalavya", "#mahabharat", "#dronacharya", "#mythology", "#hindu"],
        pinned_comment="Drona ne sahi kiya ya Ekalavya ke saath nainsaafi hui? 👇",
        sources=_SOURCES),
}

USED_ASSETS, CREDITS_FILES = [], []      # everything in this video is drawn in code


def draw(cr, t, tl):
    import scenes_ekalavya as S
    S.draw(cr, t, tl)


def sfx(tl):
    import scenes_ekalavya as S
    return S.sfx(tl)
