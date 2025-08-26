import sys
from PyQt5.QtWidgets import QMainWindow
from PyQt5.QtWidgets import QApplication
from PyQt5.QtWidgets import QMessageBox
from PyQt5.uic import loadUi
import pymysql
from PyQt5.QtWidgets import QTableWidgetItem

class database(QMainWindow):
    def __init__(self):
        QMainWindow.__init__(self)
        loadUi('form_database.ui',self)
        self.setWindowTitle('Pemprograman Python')
        self.btnBuatDatabase.clicked.connect(self.buatDatabase)
        self.btnHapusDatabase.clicked.connect(self.hapusDatabase)
        self.btnKoneksi.clicked.connect(self.cek_koneksi)
        self.btnTampilDatabase.clicked.connect(self.tampilDatabase)
        self.tabelDatabase.cellClicked.connect(self.tabelKlik)

    def tampilPesan(self, pesan):
        msgbox=QMessageBox()
        msgbox.setIcon(QMessageBox.Information)
        msgbox.setWindowTitle('')
        msgbox.setText(pesan)
        msgbox.exec_()

    def buatDatabase (self):
        #koneksi ke server MySQL
        con=pymysql.connect(host="localhost",user="root",password="")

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
        con=pymysql.connect(host="localhost",user="root",password="")

        #menghapus database
        nama_db=self.lblNamaDatabase.text()
        query=f"DROP DATABASE `{nama_db}`"
        cursor=con.cursor()
        cursor.execute(query)

        #menutup koneksi
        con.close()

        #menampilkan pesan memanggil fungsi tampil pesan
        self.tampilPesan("database berhasil dihapus")
        
    def cek_koneksi(self):
        try:
            conn = pymysql.connect(
                host="127.0.0.1",
                user="root",
                password="",
                port=3306
            )
            self.tampilPesan("✅ Koneksi berhasil!")
        except Exception as e:
            self.tampilPesan(f"❌ Koneksi gagal!\n{e}")
        finally:
            if 'conn' in locals() and conn.open:  # kalau koneksi masih terbuka
                conn.close()

    def tampilDatabase(self):
        #koneksi
            conn=pymysql.connect(host="localhost",user="root",password="")

        #menampilkan database
            query="SHOW DATABASES"
            cursor=conn.cursor()
            cursor.execute(query)
            data_database=cursor.fetchall()

        #menutup koneksi
            conn.close()

        #tampilkan database pada tabel
            n_database=len(data_database)
            self.tabelDatabase.setRowCount(n_database)
            row=0

            for x in data_database:
                self.tabelDatabase.setItem(row,0,QTableWidgetItem(x[0]))
                row=row+1
                
    def tabelKlik(self, row, column):
        #ambil namadatabase yang di click
        nama_db=self.tabelDatabase.item(row,column).text()

        #tampilkan di label
        self.lblNamaDatabase.setText(f"{nama_db}")
                         
                

if __name__=="__main__":
    app=QApplication(sys.argv)
    form=database()
    form.show()
    sys.exit(app.exec_())
        
        
