def ai_suggest(title: str ,details: str=""):
    text = f"{title} {details}".lower()

    if any(k in text for k in ["sınav" , "final" , "vize" , "deadline" , "acil" , "yarın"]):
        priority = "Yüksek"
    elif any(k in text for k in ["ödev" , "proje" , "sunum" , "mail"]):
        priority ="Orta"
    else:
        priority="Düşük"

    if any(k in text for k in["sunum" , "proje" , "rapor"]):
        est=120
    elif any(k in text for k in["ödev" , "çalış" , "tekrar"]):
        est=60
    elif any(k in text for k in["mail" , "ara" , "mesaj"]):
        est=10
    else:
        est=25

    if priority == "Yüksek":
        suggestes_time = "Sabah"
    elif est >=60:
        suggestes_time = ";Öğleden sonra"
    else:
        suggestes_time = "Akşam"
    
    return priority , est , suggestes_time