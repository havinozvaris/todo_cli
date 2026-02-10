from database import init_db 
from models import add_task , list_tasks , mark_done , delete_tasks , today_plan

def menu():
    print("\n--- TO DO ---\n")
    print("1-Görev ekle")
    print("2-Görevleri listele (aktif)")
    print("3-Görevleri listele (tümü)")
    print("4-Tamamlandı işaretle")
    print("5-Görev sil")
    print("6-Bugünün planını oluştur")
    print("7-Çıkış")

def main():
    init_db()
    print("DB hazır")

    while True:
        menu()
        secim = input("Seçim: ").strip()

        if secim == "7":
            print("Çıkış yapılıyor...")
            break
        elif secim == "1":
            title = input("Başlık: ").strip()
            details = input("Detay (opsiyonel): ").strip()
            if not title:
                print("Başlık boş olamaz!")
                continue
            task_id , pr , est , sug = add_task(title , details)
            print(f"Görev eklendi."
                  f" (ID: {task_id}) |" 
                  f" AI: Öncelik={pr} ,"
                  f" süre={est}dk ,"
                  f" zaman={sug}"
                )

        elif secim == "2":
            rows = list_tasks(show_done=False)
            if not rows:
                print("Aktif görev yok.")
            else:
                print("\n--- Aktif Görevler ---\n")
                for task_id , title , pr , est , sug , done , created in rows:
                    print(f"{task_id}) {title} | {pr} | {est}dk | {sug}")
        
        elif secim == "3":
            rows = list_tasks(show_done=True)
            if not rows:
                print("Görev yok.")
            else:
                print("\n--- Tüm Görevler ---\n")
                for tasks_id , title , pr , est , sug , done , created in rows:
                    durum = "Tamamlandı" if done == 1 else "Devam ediyor"
                    print(f"{tasks_id}) [{durum}] {title} | {pr} | {est}dk | {sug}")
        elif secim == "4":
            t = input("Tamamlanacak göre ID: ").strip()
            try:
                t_id = int(t)
            except ValueError:
                print("Hata: ID sayısal olmalı!")
                continue

            ok = mark_done(t_id)
            print("Görev tamamlandı." if ok == 1 else "Hata: ID bulunamadı.")

        elif secim == "5":
            t = input("Silinecek görev ID: ").strip()
            try:
                t_id = int(t)
            except ValueError:
                print("Hata: ID sayısaş olmalıdır.")
                continue
            ok = delete_tasks(t_id)
            print("Görev silindi." if ok==1 else "Hata: ID bulunamadı.")

        elif secim == "6":
            t = input("Bugün kaç dakika vaktin var ? : ").strip()
            try:
                total = int(t)
            except ValueError:
                print("Sayı giriniz.")
                continue
            plan, used = today_plan(total)
            kalan = total - used
            print("\n--- Bugünün Planı ---\n")
            if not plan:
                print("Bugün için uygun görev yok.")
            else:
                for tid , title ,pr ,est in plan:
                    print(f"- {title} | {pr} | {est} dk")
                print(f"\nKullanılan süre: {used} dk")
                print(f"Kalan süre: {kalan} dk")

        else:
            print("Geçersiz seçim. Lütfen 1-7 arası değer giriniz.")
if __name__ == "__main__":
    main()
