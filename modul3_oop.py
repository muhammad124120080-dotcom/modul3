"""
Modul 3: Object Oriented Programming (OOP) dengan Python
Implementasi lengkap untuk semua latihan dan tugas akhir
"""

import random
from datetime import datetime

# ============================================
# 3.1 Konsep Dasar Kelas dan Objek - Latihan
# ============================================

class Mahasiswa:
    """Kelas untuk latihan 3.1"""
    def __init__(self, nama, nim, prodi):
        self.nama = nama
        self.nim = nim
        self.prodi = prodi
    
    def tampilkan_data(self):
        print(f"Nama: {self.nama}, NIM: {self.nim}, Prodi: {self.prodi}")

# ============================================
# 3.2 Konsep Encapsulation - Latihan
# ============================================

class SensorEncapsulation:
    """Kelas untuk latihan 3.2 dengan encapsulation"""
    def __init__(self, id_sensor, lokasi, nilai_sinyal=0):
        self.__id = id_sensor  # private attribute
        self.lokasi = lokasi   # public attribute
        self.__nilai_sinyal = self.__validasi_sinyal(nilai_sinyal)  # private attribute
    
    def __validasi_sinyal(self, nilai):
        """Validasi nilai sinyal"""
        if nilai >= 0 and nilai <= 100:
            return nilai
        else:
            print("Nilai sinyal tidak valid! Menggunakan nilai default 0.")
            return 0
    
    # Getter method
    def get_nilai_sinyal(self):
        return self.__nilai_sinyal
    
    # Setter method
    def set_nilai_sinyal(self, nilai_baru):
        if nilai_baru >= 0 and nilai_baru <= 100:
            self.__nilai_sinyal = nilai_baru
            print(f"Nilai sinyal berhasil diubah menjadi: {nilai_baru}")
        else:
            print("Error: Nilai sinyal harus antara 0 dan 100")
    
    def get_id(self):
        return self.__id
    
    def tampilkan_info(self):
        print(f"Sensor ID: {self.__id}")
        print(f"Lokasi: {self.lokasi}")
        print(f"Nilai Sinyal: {self.__nilai_sinyal}")

# ============================================
# 3.3 Inheritance (Pewarisan) - Latihan
# ============================================

class AlatGeofisika:
    """Kelas dasar untuk alat geofisika"""
    def __init__(self, nama, tipe):
        self.nama = nama
        self.tipe = tipe
    
    def info(self):
        return f"Nama alat: {self.nama}, Tipe: {self.tipe}"

class Magnetometer(AlatGeofisika):
    """Kelas turunan Magnetometer"""
    def __init__(self, nama, tipe, sensitivitas, rentang_pengukuran):
        super().__init__(nama, tipe)
        self.sensitivitas = sensitivitas
        self.rentang_pengukuran = rentang_pengukuran
    
    def info(self):
        info_dasar = super().info()
        return f"{info_dasar}, Sensitivitas: {self.sensitivitas} nT, Rentang: {self.rentang_pengukuran} nT"

class Gravimeter(AlatGeofisika):
    """Kelas turunan Gravimeter"""
    def __init__(self, nama, tipe, akurasi, kapasitas_baterai):
        super().__init__(nama, tipe)
        self.akurasi = akurasi
        self.kapasitas_baterai = kapasitas_baterai
    
    def info(self):
        info_dasar = super().info()
        return f"{info_dasar}, Akurasi: {self.akurasi} mGal, Baterai: {self.kapasitas_baterai} jam"

# ============================================
# 3.4 Polymorphism - Latihan
# ============================================

class SensorPolymorphism:
    """Kelas dasar untuk polymorphism"""
    def baca_data(self):
        return "Membaca data umum sensor..."

class SensorSeismik(SensorPolymorphism):
    """Kelas turunan SensorSeismik"""
    def baca_data(self):
        return "Membaca data amplitude seismik dengan filter low-pass..."

class SensorMagnetik(SensorPolymorphism):
    """Kelas turunan SensorMagnetik"""
    def baca_data(self):
        return "Membaca data medan magnet dengan kalibrasi temperatur..."

# ============================================
# 3.5 Studi Kasus Geofisika - Manajemen Data Sensor
# ============================================

class Sensor:
    """Kelas dasar untuk studi kasus"""
    def __init__(self, nama, lokasi):
        self.nama = nama
        self.lokasi = lokasi
        self.data = []

class SensorSeismic(Sensor):
    """Kelas untuk sensor seismic"""
    def __init__(self, nama, lokasi, frekuensi):
        super().__init__(nama, lokasi)
        self.frekuensi = frekuensi
    
    def tambah_data(self, nilai):
        self.data.append(nilai)
        print(f"Data amplitude {nilai} berhasil ditambahkan ke sensor {self.nama}")
    
    def rata_amplitudo(self):
        if len(self.data) > 0:
            return sum(self.data) / len(self.data)
        return 0

class SensorMagnetikKasus(Sensor):
    """Kelas untuk sensor magnetik (studi kasus)"""
    def __init__(self, nama, lokasi, sensitivitas):
        super().__init__(nama, lokasi)
        self.sensitivitas = sensitivitas
    
    def tambah_data(self, nilai):
        # Data magnetik biasanya dalam nanoTesla (nT)
        self.data.append(nilai)
        print(f"Data magnetik {nilai} nT berhasil ditambahkan ke sensor {self.nama}")
    
    def rata_data(self):
        if len(self.data) > 0:
            return sum(self.data) / len(self.data)
        return 0

# ============================================
# TUGAS AKHIR PRAKTIKUM - Sistem Manajemen Sensor
# ============================================

class SensorBase:
    """Kelas dasar untuk sistem manajemen sensor"""
    def __init__(self, id_sensor, nama, lokasi):
        self.id = id_sensor
        self.nama = nama
        self.lokasi = lokasi
        self.status = "nonaktif"  # default status
        self.data = []
        self.waktu_rekam = []
    
    def aktifkan_sensor(self):
        self.status = "aktif"
        print(f"Sensor {self.nama} (ID: {self.id}) telah diaktifkan")
    
    def nonaktifkan_sensor(self):
        self.status = "nonaktif"
        print(f"Sensor {self.nama} (ID: {self.id}) telah dinonaktifkan")
    
    def rekam_data(self):
        if self.status == "aktif":
            # Hasil pembacaan acak antara 0-100
            nilai = random.uniform(0, 100)
            self.data.append(round(nilai, 2))
            self.waktu_rekam.append(datetime.now().strftime("%H:%M:%S"))
            return nilai
        else:
            print(f"Error: Sensor {self.nama} tidak aktif!")
            return None
    
    def get_jumlah_data(self):
        return len(self.data)
    
    def get_rata_rata(self):
        if len(self.data) > 0:
            return round(sum(self.data) / len(self.data), 2)
        return 0
    
    def get_info(self):
        return {
            'nama': self.nama,
            'lokasi': self.lokasi,
            'status': self.status,
            'jumlah_data': self.get_jumlah_data(),
            'rata_rata': self.get_rata_rata()
        }

class SensorSeismicTugas(SensorBase):
    """Sensor seismic untuk tugas akhir"""
    def __init__(self, id_sensor, nama, lokasi, frekuensi_sampling):
        super().__init__(id_sensor, nama, lokasi)
        self.frekuensi_sampling = frekuensi_sampling  # Hz
    
    def rekam_data(self):
        # Override untuk seismic: data antara 0-10 (skala Richter)
        if self.status == "aktif":
            nilai = random.uniform(0, 10)
            self.data.append(round(nilai, 2))
            self.waktu_rekam.append(datetime.now().strftime("%H:%M:%S"))
            return nilai
        else:
            print(f"Error: Sensor {self.nama} tidak aktif!")
            return None
    
    def get_info(self):
        info = super().get_info()
        info['tipe'] = 'Seismic'
        info['frekuensi_sampling'] = f"{self.frekuensi_sampling} Hz"
        return info

class SensorGravitasiTugas(SensorBase):
    """Sensor gravitasi untuk tugas akhir"""
    def __init__(self, id_sensor, nama, lokasi, akurasi):
        super().__init__(id_sensor, nama, lokasi)
        self.akurasi = akurasi  # dalam mGal
    
    def rekam_data(self):
        # Override untuk gravitasi: data antara 978000-978100 mGal (nilai normal)
        if self.status == "aktif":
            nilai = random.uniform(978000, 978100)
            self.data.append(round(nilai, 2))
            self.waktu_rekam.append(datetime.now().strftime("%H:%M:%S"))
            return nilai
        else:
            print(f"Error: Sensor {self.nama} tidak aktif!")
            return None
    
    def get_info(self):
        info = super().get_info()
        info['tipe'] = 'Gravitasi'
        info['akurasi'] = f"{self.akurasi} mGal"
        return info

class SistemManajemenSensor:
    """Sistem untuk mengelola semua sensor"""
    def __init__(self):
        self.sensors = []
    
    def tambah_sensor(self, sensor):
        self.sensors.append(sensor)
        print(f"Sensor {sensor.nama} berhasil ditambahkan ke sistem")
    
    def aktifkan_semua_sensor(self):
        for sensor in self.sensors:
            sensor.aktifkan_sensor()
    
    def rekam_data_semua(self):
        print("\n--- Memulai perekaman data dari semua sensor ---")
        for sensor in self.sensors:
            if sensor.status == "aktif":
                data = sensor.rekam_data()
                if data:
                    print(f"Data direkam dari {sensor.nama}: {data}")
    
    def tampilkan_laporan(self):
        print("\n" + "="*80)
        print("LAPORAN SISTEM MANAJEMEN SENSOR GEOFSIKA")
        print("="*80)
        print(f"{'No':<3} {'Nama Sensor':<20} {'Lokasi':<15} {'Status':<12} {'Jumlah Data':<12} {'Rata-rata':<10} {'Tipe/Spesifikasi':<20}")
        print("-"*80)
        
        for i, sensor in enumerate(self.sensors, 1):
            info = sensor.get_info()
            tipe_spesifikasi = f"{info.get('tipe', 'Umum')}"
            if 'frekuensi_sampling' in info:
                tipe_spesifikasi += f" ({info['frekuensi_sampling']})"
            elif 'akurasi' in info:
                tipe_spesifikasi += f" ({info['akurasi']})"
            
            print(f"{i:<3} {info['nama']:<20} {info['lokasi']:<15} {info['status']:<12} {info['jumlah_data']:<12} {info['rata_rata']:<10} {tipe_spesifikasi:<20}")
        
        print("="*80)
        total_data = sum(sensor.get_jumlah_data() for sensor in self.sensors)
        print(f"Total sensor: {len(self.sensors)} | Total data: {total_data}")
        print("="*80)

# ============================================
# FUNGSI UTAMA UNTUK MENJALANKAN SEMUA LATIHAN
# ============================================

def main():
    print("="*80)
    print("MODUL 3: OBJECT ORIENTED PROGRAMMING (OOP) DENGAN PYTHON")
    print("="*80)
    
    # ====================
    # 3.1 Latihan Mahasiswa
    # ====================
    print("\n--- 3.1 Konsep Dasar Kelas dan Objek ---")
    mhs1 = Mahasiswa("Budi Santoso", "123456789", "Geofisika")
    mhs2 = Mahasiswa("Siti Aminah", "987654321", "Geologi")
    mhs3 = Mahasiswa("Ahmad Rizki", "456789123", "Teknik Geomatika")
    
    print("Data Mahasiswa:")
    mhs1.tampilkan_data()
    mhs2.tampilkan_data()
    mhs3.tampilkan_data()
    
    # ====================
    # 3.2 Latihan Encapsulation
    # ====================
    print("\n\n--- 3.2 Konsep Encapsulation ---")
    sensor1 = SensorEncapsulation("SENS001", "Gedung A", 75)
    
    print("Mengakses melalui method:")
    sensor1.tampilkan_info()
    
    print("\nMencoba mengubah nilai sinyal:")
    sensor1.set_nilai_sinyal(85)  # Valid
    sensor1.set_nilai_sinyal(-5)  # Tidak valid
    sensor1.set_nilai_sinyal(120) # Tidak valid
    
    print("\nMencoba akses langsung ke atribut private (tidak akan berhasil):")
    print("sensor1.lokasi:", sensor1.lokasi)  # Bisa diakses
    # print(sensor1.__nilai_sinyal)  # Ini akan error
    
    # ====================
    # 3.3 Latihan Inheritance
    # ====================
    print("\n\n--- 3.3 Inheritance (Pewarisan) ---")
    
    # Membuat list dengan elemen duplikat (sesuai instruksi no.4)
    alat_list = ["magnetometer", "gravimeter", "magnetometer", "seismograf", "gravimeter"]
    print(f"List asli dengan duplikat: {alat_list}")
    
    # Mengubah menjadi set untuk menghapus duplikasi
    alat_set = set(alat_list)
    print(f"Set setelah menghapus duplikat: {alat_set}")
    
    # Membuat objek alat geofisika
    magnet1 = Magnetometer("Proton Magnetometer", "Portable", 0.1, "20,000-100,000")
    grav1 = Gravimeter("Lacoste Gravimeter", "Absolute", 0.01, 48)
    
    print("\nInformasi Alat Geofisika:")
    print("1.", magnet1.info())
    print("2.", grav1.info())
    
    # ====================
    # 3.4 Latihan Polymorphism
    # ====================
    print("\n\n--- 3.4 Polymorphism ---")
    
    # Membuat objek dari berbagai kelas sensor
    sensor_umum = SensorPolymorphism()
    sensor_seismik = SensorSeismik()
    sensor_magnetik = SensorMagnetik()
    
    # Membuat list berisi semua objek sensor
    semua_sensor = [sensor_umum, sensor_seismik, sensor_magnetik]
    
    print("Memanggil method baca_data() untuk semua sensor:")
    for i, sensor in enumerate(semua_sensor, 1):
        print(f"{i}. {sensor.baca_data()}")
    
    # ====================
    # 3.5 Studi Kasus Geofisika
    # ====================
    print("\n\n--- 3.5 Studi Kasus Geofisika - Manajemen Data Sensor ---")
    
    # Membuat objek sensor
    seismic1 = SensorSeismic("Seismic-01", "Stasiun Gunungapi", 100)
    magnetik1 = SensorMagnetikKasus("Magnetik-01", "Stasiun Geomagnet", 0.05)
    
    # Menambahkan data amplitude
    print("Menambahkan data ke sensor seismic:")
    for i in range(5):
        nilai = random.uniform(0, 5)
        seismic1.tambah_data(round(nilai, 2))
    
    print("\nMenambahkan data ke sensor magnetik:")
    for i in range(5):
        nilai = random.uniform(20000, 50000)
        magnetik1.tambah_data(round(nilai, 2))
    
    # Menampilkan rata-rata
    print(f"\nRata-rata amplitude sensor seismic: {seismic1.rata_amplitudo():.2f}")
    print(f"Rata-rata data sensor magnetik: {magnetik1.rata_data():.2f} nT")
    
    # Simulasi pencatatan otomatis
    print("\n--- Simulasi Pencatatan Otomatis (10 kali pembacaan) ---")
    for i in range(10):
        nilai_seismic = random.uniform(0, 3)
        nilai_magnetik = random.uniform(30000, 40000)
        
        seismic1.tambah_data(round(nilai_seismic, 2))
        magnetik1.tambah_data(round(nilai_magnetik, 2))
    
    print(f"Rata-rata akhir seismic: {seismic1.rata_amplitudo():.2f}")
    print(f"Rata-rata akhir magnetik: {magnetik1.rata_data():.2f} nT")
    
    # ====================
    # TUGAS AKHIR PRAKTIKUM
    # ====================
    print("\n\n" + "="*80)
    print("TUGAS AKHIR PRAKTIKUM - Sistem Manajemen Sensor Geofisika")
    print("="*80)
    
    # Membuat sistem manajemen sensor
    sistem = SistemManajemenSensor()
    
    # Membuat beberapa sensor
    sensor_seismic1 = SensorSeismicTugas("SS001", "Seismic Merapi", "Gunung Merapi", 200)
    sensor_seismic2 = SensorSeismicTugas("SS002", "Seismic Krakatau", "Krakatau", 150)
    sensor_gravitasi1 = SensorGravitasiTugas("SG001", "Gravitasi Jawa", "Jawa Tengah", 0.01)
    sensor_gravitasi2 = SensorGravitasiTugas("SG002", "Gravitasi Sumatera", "Sumatera Barat", 0.02)
    
    # Menambahkan sensor ke sistem
    sistem.tambah_sensor(sensor_seismic1)
    sistem.tambah_sensor(sensor_seismic2)
    sistem.tambah_sensor(sensor_gravitasi1)
    sistem.tambah_sensor(sensor_gravitasi2)
    
    # Mengaktifkan semua sensor
    sistem.aktifkan_semua_sensor()
    
    # Melakukan perekaman data beberapa kali
    print("\n--- Melakukan perekaman data ---")
    for i in range(3):
        print(f"\nPerekaman ke-{i+1}:")
        sistem.rekam_data_semua()
    
    # Menampilkan laporan
    sistem.tampilkan_laporan()
    
    # Demonstrasi tambahan: menonaktifkan satu sensor
    print("\n--- Demonstrasi: Menonaktifkan sensor Seismic Merapi ---")
    sensor_seismic1.nonaktifkan_sensor()
    
    # Melakukan perekaman lagi
    print("\n--- Perekaman setelah menonaktifkan sensor ---")
    sistem.rekam_data_semua()
    
    # Menampilkan laporan akhir
    sistem.tampilkan_laporan()
    
    print("\n" + "="*80)
    print("SELESAI: Semua latihan dan tugas akhir telah diimplementasikan")
    print("="*80)

if __name__ == "__main__":
    main()