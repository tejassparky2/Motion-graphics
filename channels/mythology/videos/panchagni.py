"""Mythology video 28 (Hindi only; owner, 22 Nov 2026: "Make 1 in hindi for today please pick interesting topic like
previous we uploaded one what happens after dead"): where the soul goes after death, as the Chandogya Upanishad tells
it (the teaching of the five fires). Same family as the Garuda Purana videos that did well (the viewer's own fate),
from a different kind of text (an Upanishad) and told as a story: a young scholar who "knew everything" cannot answer
a king's five questions; his father goes to the king to learn; the king reveals two paths after death. The path of
light never returns; the path of smoke goes to the moon and comes back as rain, grain and a new birth. Mid-story
question: but how do they come back? Callback: today's rain. Ending: which path would you choose? Three names only
(Shvetaketu, his father Uddalaka, King Pravahana). Look: Togalu Gombeyaata shadow puppets, short Hindi labels.

Facts (Chandogya Upanishad, Swami Nikhilananda / Max Mueller translations; the same story in Brihadaranyaka 6.2):
- 5.3.1-3: Shvetaketu, Aruni's grandson (Uddalaka's son), comes to the assembly of the Panchalas; King Pravahana
  Jaivali asks whether his father has taught him; "yes, sir"; the king asks five questions: where people go from
  here, how they return, where the path of the gods and the path of the fathers part, why that world is not filled
  up, how at the fifth offering water comes to be called man. He cannot answer one.
- 5.3.4-7: he goes home hurt ("you said you had taught me"); the father does not know either and goes to the king to
  learn; the king says this knowledge had never before gone to the Brahmanas, it belonged to the Kshatriyas (the reel:
  "until now only kings knew it").
- 5.10.1-2: those who know this and who in the forest worship with faith and austerity go to the light and on to
  Brahman: the path of the gods (devayana), from which there is no return.
- 5.10.3-4: those who in the village do sacrifices, works of public good and give alms go to the smoke and on to the
  moon (the path of the fathers); they stay there as long as their merit lasts.
- 5.10.5-6: then they return the way they came: to space, to wind, to smoke, to mist, to cloud, to rain; they are born
  as rice, barley, herbs, trees, sesame and beans; whoever eats the food and begets offspring, they become like him.
- 5.10.8: a third place, tiny creatures born and dying again and again: "therefore that world is never filled".
"""
from channel import ASSETS_ROOT, MUSIC, NARRATORS, NARRATOR_LABEL, REVEAL_GAP, TAIL  # noqa: F401

G = REVEAL_GAP
SCRIPTS = {   # one short, whole sentence per line, so every sentence gets its own take and a real pause after it
    "hi": [
        dict(id="p01", text="उपनिषद कहते हैं, मरने के बाद आत्मा बारिश बनकर धरती पर लौटती है।", gap=G),
        dict(id="p02", text="ये राज़, एक राजा ने एक लड़के को बताया था।"),
        dict(id="p03", text="लड़के का नाम था श्वेतकेतु।"),
        dict(id="p04", text="उसके पिता उद्दालक ने उसे सब कुछ पढ़ाया था।"),
        dict(id="p05", text="एक दिन श्वेतकेतु, राजा प्रवाहण के महल में पहुँचा।"),
        dict(id="p06", text="राजा ने पूछा: क्या तुम्हारे पिता ने तुम्हें सब सिखाया है?"),
        dict(id="p07", text="श्वेतकेतु बोला: हाँ, सब कुछ!", gap=G),
        dict(id="p08", text="तो राजा ने उससे पाँच सवाल पूछे।"),
        dict(id="p09", text="मरने के बाद, इंसान कहाँ जाता है?"),
        dict(id="p10", text="वो वापस कैसे आता है?"),
        dict(id="p11", text="रोज़ इतने लोग मरते हैं, तो वो दुनिया भर क्यों नहीं जाती?", gap=G),
        dict(id="p12", text="श्वेतकेतु एक का भी जवाब नहीं दे पाया!", gap=G),
        dict(id="p13", text="वो घर लौटकर पिता से बोला: आपने तो कहा था, सब सिखा दिया!"),
        dict(id="p14", text="पर पिता को भी इन सवालों के जवाब नहीं पता थे।"),
        dict(id="p15", text="तो पिता खुद, राजा के पास सीखने गए।"),
        dict(id="p16", text="राजा बोला: आज तक ये राज़, सिर्फ़ राजाओं को पता था।", gap=G),
        dict(id="p17", text="फिर राजा ने बताया: मरने के बाद, दो रास्ते होते हैं।"),
        dict(id="p18", text="पहला रास्ता रोशनी का है।"),
        dict(id="p19", text="जो सच्चे मन से भगवान को खोजते हैं, वो रोशनी के रास्ते से ऊपर जाते हैं।"),
        dict(id="p20", text="और वो कभी वापस नहीं लौटते।", gap=G),
        dict(id="p21", text="दूसरा रास्ता धुएँ का है।"),
        dict(id="p22", text="जो अच्छे काम और दान करते हैं, वो धुएँ के रास्ते से चाँद तक जाते हैं।"),
        dict(id="p23", text="जब उनके अच्छे कामों का फल खत्म होता है, तो वो वापस लौटते हैं।", gap=G),
        dict(id="p24", text="पर वो वापस आते कैसे हैं?", gap=G),
        dict(id="p25", text="पहले वो हवा बनते हैं, फिर धुआँ, फिर बादल।"),
        dict(id="p26", text="फिर बादल से बारिश बनकर, वो धरती पर गिरते हैं।"),
        dict(id="p27", text="बारिश से अनाज उगता है, और वो अनाज कोई इंसान खाता है।"),
        dict(id="p28", text="और उसी अनाज से, एक नया बच्चा जन्म लेता है!", gap=G),
        dict(id="p29", text="इसीलिए वो दुनिया कभी भरती नहीं, क्योंकि आत्माएँ लौटती रहती हैं।", gap=G),
        dict(id="p30", text="यानी आज जो बारिश गिरी, वो शायद किसी का अगला जन्म है।", gap=G),
        dict(id="p31", text="तो बताओ, आप रोशनी वाला रास्ता चुनोगे, या वापस लौटना? कमेंट में बताओ।"),
    ],
}

_SOURCES = ["Chandogya Upanishad 5.3-5.10", "Brihadaranyaka Upanishad 6.2"]
METADATA = {
    "hi": dict(
        title="Marne ke baad aatma baarish bankar lautti hai?",
        caption="Upanishad kehte hain: marne ke baad aatma baarish bankar dharti par lautti hai 😳\n\n"
                "Shvetaketu ko laga woh sab jaanta hai. Phir Raja Pravahan ne 5 sawaal pooche, aur woh ek ka bhi "
                "jawaab nahi de paaya. Raja ne raaz bataya: marne ke baad do raaste hain. Roshni ka raasta, jahan se "
                "koi nahi lautta. Aur dhuen ka raasta: chaand tak, phir hawa, baadal, baarish, anaaj... aur ek naya "
                "janm.\n\n"
                "Aap kaunsa raasta chunoge? Comment mein batao 👇",
        yt_title="Marne Ke Baad Aatma Baarish Bankar Lautti Hai? 😳 | Chandogya Upanishad",
        yt_description="Shvetaketu ke pita Uddalak ne use sab padhaya tha. Par Raja Pravahan ke paanch sawaalon ka "
                       "woh ek bhi jawaab nahi de paaya: marne ke baad insaan kahan jaata hai, waapas kaise aata hai, "
                       "aur woh duniya bharti kyun nahi? Pita khud raja ke paas seekhne gaye. Raja ne bataya: marne ke "
                       "baad do raaste hain. Roshni ka raasta, jahan se koi nahi lautta. Aur dhuen ka raasta, jo chaand "
                       "tak jaata hai; punya khatam hone par aatma hawa, dhuaan, baadal aur baarish bankar dharti par "
                       "aati hai, anaaj banti hai, aur naye janm tak pahunchti hai.",
        hashtags=["#upanishad", "#marnekebaad", "#aatma", "#mythology", "#hindu"],
        pinned_comment="Aap kaunsa raasta chunoge: roshni ya waapas lautna? 👇",
        sources=_SOURCES),
}

USED_ASSETS, CREDITS_FILES = [], []      # everything in this video is drawn in code


def draw(cr, t, tl):
    import scenes_panchagni as S
    S.draw(cr, t, tl)


def sfx(tl):
    import scenes_panchagni as S
    return S.sfx(tl)
