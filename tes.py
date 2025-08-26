import mysql.connector

def test_mysql():
    try:
        # coba koneksi ke MySQL
        conn = mysql.connector.connect(
            host="127.0.0.1",   # atau "localhost"
            user="root",        # default XAMPP user
            password="",        # default XAMPP biasanya kosong
            port=3306           # port default MySQL
        )

        if conn.is_connected():
            print("✅ Koneksi ke MySQL berhasil!")

            # tes query sederhana
            cursor = conn.cursor()
            cursor.execute("SHOW DATABASES")

            print("\n📂 Daftar Database:")
            for db in cursor.fetchall():
                print(" -", db[0])

            cursor.close()
        else:
            print("❌ Koneksi gagal")

    except mysql.connector.Error as e:
        print("❌ Error MySQL:", e)

    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()
            print("\n🔒 Koneksi ditutup.")

if __name__ == "__main__":
    test_mysql()
