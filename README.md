PROJECT UAS  
KLASIFIKASI SENTIMEN TEKS MENGGUNAKAN ALGORITMA NAIVE BAYES  

Project ini merupakan tugas Ujian Akhir Semester (UAS) pada mata kuliah Natural Language Processing (SIF405). Sistem yang dibangun bertujuan untuk mengklasifikasikan teks komentar ke dalam tiga kategori sentimen, yaitu Positif, Netral, dan Negatif menggunakan algoritma Naive Bayes.

INFORMASI MATA KULIAH  
Mata Kuliah : Natural Language Processing (SIF405)  
Tahun Ajaran : Ganjil 2025/2026  

IDENTITAS MAHASISWA  
Nama : Vandi Darussalam  
NIM  : 24146055  

DESKRIPSI PROJECT  
Sistem klasifikasi sentimen ini dibangun menggunakan bahasa pemrograman Python. Data teks terlebih dahulu diproses melalui tahapan preprocessing yang meliputi case folding, tokenizing, stopword removal, dan stemming menggunakan Sastrawi Stemmer. Selanjutnya, data teks direpresentasikan dalam bentuk numerik menggunakan metode TF-IDF dan diklasifikasikan menggunakan algoritma Multinomial Naive Bayes.

DATASET  
Dataset yang digunakan berupa kumpulan komentar teks yang telah diberi label sentimen dan disimpan dalam format CSV. Dataset memiliki dua kolom, yaitu review_text sebagai teks komentar dan sentiment sebagai label sentimen dengan ketentuan:
0 = Negatif  
1 = Netral  
2 = Positif  

PREPROCESSING TEKS  
Tahapan preprocessing yang dilakukan bertujuan untuk membersihkan data teks agar lebih mudah diproses oleh model. Proses ini meliputi pengubahan teks menjadi huruf kecil, pemecahan teks menjadi kata, penghapusan stopword Bahasa Indonesia, serta stemming untuk mendapatkan kata dasar.

ALGORITMA KLASIFIKASI  
Algoritma yang digunakan dalam project ini adalah Multinomial Naive Bayes. Algoritma ini dipilih karena efektif dan efisien dalam melakukan klasifikasi teks berbasis frekuensi kata. Representasi teks menggunakan TF-IDF digunakan untuk meningkatkan kualitas fitur yang digunakan dalam proses pelatihan model.

EVALUASI MODEL  
Evaluasi model dilakukan menggunakan classification report yang mencakup metrik accuracy, precision, recall, dan F1-score. Selain itu, confusion matrix digunakan untuk melihat perbandingan antara hasil prediksi dan label sentimen yang sebenarnya.

STRUKTUR PROJECT  
sentimen_nb_vandi  
├── vandi.py  
├── text_preprocess.py  
├── nb_model.py  
├── dataset_sentimen.csv  
├── requirements.txt  
└── README.md  

CARA MENJALANKAN PROGRAM  
1. Pastikan Python sudah terinstall pada komputer.  
2. Install seluruh library yang dibutuhkan dengan perintah:
   pip install -r requirements.txt  
3. Jalankan program utama dengan perintah:
   python vandi.py  

Hasil evaluasi model akan ditampilkan langsung pada terminal.

KESIMPULAN  
Berdasarkan hasil pengujian, algoritma Naive Bayes mampu melakukan klasifikasi sentimen teks dengan cukup baik. Sistem ini dapat dijadikan sebagai metode dasar dalam analisis sentimen berbasis teks dan masih dapat dikembangkan lebih lanjut dengan penambahan data maupun metode klasifikasi lainnya.
