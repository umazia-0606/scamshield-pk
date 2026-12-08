import streamlit as st
from analyzer import analyze
from rules import RULES
from rules_en import RULES_EN

TEXT = {
    "English": {
        "intro": "Paste any SMS or WhatsApp message to check if it is a scam.",
        "label": "Paste the message here",
        "button": "Check message",
        "score": "Risk Score",
        "scam": "🚨 This looks like a SCAM! Do not reply or click any link.",
        "suspicious": "⚠️ This looks suspicious. Be careful.",
        "safe": "✅ This looks safe.",
        "flags": "Red flags",
        "empty": "Please write a message first.",
        "caption": "This tool is for guidance only. If unsure, call your bank's official helpline.",
        "rules": RULES_EN,
    },
    "Roman Urdu": {
        "intro": "Koi bhi SMS ya WhatsApp message paste karein, pata karein scam hai ya nahi.",
        "label": "Message yahan likhein",
        "button": "Check karein",
        "score": "Risk Score",
        "scam": "🚨 SCAM lag raha hai! Koi jawab ya link click na karein.",
        "suspicious": "⚠️ Shak wala message hai, ehtiyat karein.",
        "safe": "✅ Mehfooz lag raha hai.",
        "flags": "Red flags",
        "empty": "Pehle message likhein.",
        "caption": "Ye tool sirf rehnumai ke liye hai. Shak ho to bank ki official helpline par call karein.",
        "rules": RULES,
    },
}

st.set_page_config(page_title="ScamShield PK", page_icon="🛡️")
lang = st.sidebar.radio("Language / Zaban", ["English", "Roman Urdu"])
t = TEXT[lang]

st.title("🛡️ ScamShield PK")
st.write(t["intro"])

msg = st.text_area(t["label"], height=150)

if st.button(t["button"]):
    if msg.strip():
        r = analyze(msg, t["rules"])
        st.metric(t["score"], f"{r['score']}/100")
        st.progress(r["score"] / 100)
        if r["verdict"] == "SCAM":
            st.error(t["scam"])
        elif r["verdict"] == "SUSPICIOUS":
            st.warning(t["suspicious"])
        else:
            st.success(t["safe"])
        if r["reasons"]:
            st.subheader(t["flags"])
            for reason in r["reasons"]:
                st.write("•", reason)
    else:
        st.info(t["empty"])

st.caption(t["caption"])
