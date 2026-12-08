from analyzer import analyze


def test_scam_message():
    msg = "Mubarak! Aap ne BISP ka 25000 inaam jeeta. Abhi apna CNIC number aur OTP bhejein warna account block ho jayega. Click: bit.ly/abc"
    assert analyze(msg)["verdict"] == "SCAM"


def test_suspicious_message():
    msg = "Aapka EasyPaisa account verify karna hai, is link par click karein."
    assert analyze(msg)["verdict"] == "SUSPICIOUS"


def test_safe_message():
    assert analyze("Assalam o alaikum, kal shaam 5 baje milte hain.")["verdict"] == "SAFE"


def test_empty():
    assert analyze("")["score"] == 0
