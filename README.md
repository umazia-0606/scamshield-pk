# 🛡️ ScamShield PK

Pakistan mein aam SMS/WhatsApp scams (EasyPaisa, JazzCash, BISP, bank, parcel, job scams) pehchanne wala tool.
Message paste karein, risk score aur red flags dekhein. Roman Urdu aur English dono support.

## Features
- Risk score (0-100) aur verdict: SAFE / SUSPICIOUS / SCAM
- Red flags ki wajah dikhata hai
- Roman Urdu aur English rules
- Poore lafz ki matching (jaise "pin" ab "spinning" mein nahi pakda jata)

## Kese chalayein
```bash
git clone https://github.com/APKA-USERNAME/scamshield-pk.git
cd scamshield-pk
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests
```bash
pytest
python3 evaluate.py
```

## Limitations (kamzoriyan)
- Rule-based hai, yani sirf wohi scams pakadta hai jin ke patterns rules mein hain
- Naye scam tareeqe aur bigri hui spelling miss ho sakti hain
- Urdu script (اردو) ka support abhi bohat basic hai
- Ye rehnumai ke liye hai, final faisla nahi. Shak ho to bank ki official helpline par call karein.

## Aage ke plans
- Machine learning model (scikit-learn)
- Telegram bot
- URL checker

## Banane wali
Umiaza
