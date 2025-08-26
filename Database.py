import sys
from PyQt5.QtWidgets import QMainWindow
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QMessageBox
from PyQt5.uic import loadUi
import mysql.connector

class database(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)
        loadUi('form_database.ui',self)
        self.setWindowTitle('Pemprograman Python')
        self.btnBuatDatabase.clicked.connect(self.buatDatabase)
        self.btnHapusDatabase.clicked.connect(self.hapusDatabase)
        self.btnKoneksi.clicked.connect(self.cek_koneksi)

    def tampilPesan(self, pesan):
        msgbox=QMessageBox()
        msgbox.setIcon(QMessageBox.Information)
        msgbox.setWindowTitle('')
        msgbox.setText(pesan)
        msgbox.exec_()

    def buatDatabase (self):
        #koneksi ke server MySQL
        con=mysql.connector.connect(host="localhost",user="root",password="")

        #menciptakan database
        query="CREATE DATABASE perpustakaan_db"
        cursor=con.cursor()
        cursor.execute(query)

        #menutup koneksi
        con.close()

        #menampilkan pesan memanggil fungsi tampilpesan
        self.tampilPesan("database berhasil dibuat")

    def hapusDatabase(self):
        #koneksi ke server MySQL
        con=mysql.connector.connect(host="localhost",user="root",password="")

        #menghapus database
        query="DROP DATABASE perpustakaan_db"
        cursor=con.cursor()
        cursor.execute(query)

        #menutup koneksi
        con.close()

        #menampilkan pesan memanggil fungsi tampil pesan
        self.tampilPesan("database berhasil dihapus")

    def cek_koneksi(self):
        try:
            conn = mysql.connector.connect(
                host="127.0.0.1",
                user="root",
                password="",
                port=3306
            )
            if conn.is_connected():
                self.tampilPesan("✅ Koneksi berhasil!")
            else:
                self.tampilPesan("❌ Koneksi gagal!")
        except mysql.connector.Error as e:
            self.tampilPesan(f"Error: {e}")
        finally:
            if 'conn' in locals() and conn.is_connected():
                conn.close()
                

if __name__=="__main__":
    app=QApplication(sys.argv)
    form=database()
    form.show()
    sys.exit(app.exec_())
        
        
