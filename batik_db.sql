-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Apr 23, 2026 at 12:09 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `batik_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `id` int(10) UNSIGNED NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(255) DEFAULT NULL,
  `role` enum('admin_toko','super_admin') NOT NULL DEFAULT 'admin_toko',
  `is_active` tinyint(1) NOT NULL DEFAULT 1,
  `email` varchar(100) DEFAULT NULL,
  `nama_toko` varchar(100) DEFAULT NULL,
  `alamat_toko` text DEFAULT NULL,
  `profile_photo` varchar(255) DEFAULT NULL,
  `password_hash` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`id`, `username`, `password`, `role`, `is_active`, `email`, `nama_toko`, `alamat_toko`, `profile_photo`, `password_hash`) VALUES
(8, 'Wardatul', 'scrypt:32768:8:1$eMQAvkTxLKJsyJw5$ad8d6e7982268e6bbcd3e5e335458a1c6d04b1b69a9732d1842e1fc4d500ab0dff0a56f31bc3c919c97756d1ca0a44b616977ba528fb0369c222b913cc3e80e2', 'admin_toko', 1, 'superheru100@gmail.com', 'Wardatul', 'Paseseh,Tanjung Bumi', NULL, 'scrypt:32768:8:1$eMQAvkTxLKJsyJw5$ad8d6e7982268e6bbcd3e5e335458a1c6d04b1b69a9732d1842e1fc4d500ab0dff0a56f31bc3c919c97756d1ca0a44b616977ba528fb0369c222b913cc3e80e2'),
(9, 'Nurjennah', 'scrypt:32768:8:1$izHJggEhOsfOxXyI$29df3253a467d69eb8e61c84ce20068a6607950144388cd58f4f8471a0f35ffd5073d0c8896756bda3f3b0b3f2bc00bb76b1653824db88a5729e85b85ac9885c', 'admin_toko', 1, NULL, 'Nurjennah', 'Tanjung Bumi', NULL, 'scrypt:32768:8:1$izHJggEhOsfOxXyI$29df3253a467d69eb8e61c84ce20068a6607950144388cd58f4f8471a0f35ffd5073d0c8896756bda3f3b0b3f2bc00bb76b1653824db88a5729e85b85ac9885c'),
(10, 'syravi', 'scrypt:32768:8:1$FaLoe4uh06uz7hCg$5e008928079a6de70fe98f99e256546bd17dcc4faae90a5702af46e920ce2d7b05d0174e1d5f42cca9d6241bd7184914fc2fef4c5055111a6eb7a8f88a554e94', 'admin_toko', 1, NULL, 'Syravi_Batik', 'Mlajah,Bangkalan', NULL, 'scrypt:32768:8:1$juU26Hl9zgM2qaZI$0f88150f79b4d58470f1e19992aab52bfb746a11e145c63a2b135b640f3125edf047880248c2f863694fdc97da755f45762c91b2d8e1cd27f2b1ea105e590845'),
(11, 'Rohmi', 'scrypt:32768:8:1$AI4TSMHzaE7kmvu0$39c8d352ff5192814ca9512eaab9f7d014e7cdb9832f1a4c65766efe0615b36dc3fb120d838fae1cf468045cb683950a89f725272d94412481f0362da5e084eb', 'admin_toko', 1, NULL, 'Rohmi', 'Paseseh,Tanjung Bumi', NULL, 'scrypt:32768:8:1$AI4TSMHzaE7kmvu0$39c8d352ff5192814ca9512eaab9f7d014e7cdb9832f1a4c65766efe0615b36dc3fb120d838fae1cf468045cb683950a89f725272d94412481f0362da5e084eb'),
(29, 'admin', NULL, 'super_admin', 1, NULL, '', '', NULL, 'scrypt:32768:8:1$zhQq67hjRalamQLO$26440193f6d98c3aab0a22c46eee6f26acbaa3070981866a1cfc2b5bb6ddf240afbd9038cc7d56f696149313b20a145f0c2c65dcd118ac40a83baaeba5fcce7f'),
(33, 'Gangganada', NULL, 'admin_toko', 1, 'gangganada@gmail.com', 'Gangganada', 'Paseseh tanjung bumi', NULL, 'scrypt:32768:8:1$WriXWprcIikYbHZ8$9c5659f5252c50f8b315cc715687d9ebc7e8129542d24b3f55fe160cd8de97c89814c2e5d3a86e6d1b9ee7cd4abba8fd037de7fe652e76c1e3ea8a8d72a89958'),
(35, 'Rohma', NULL, 'admin_toko', 1, 'Rohma@gmail.com', 'Rohma', 'Paseseh Tanjung Bumi', NULL, 'scrypt:32768:8:1$kS6VchYxr7V9by35$30db4132d553b3f4a1a0fb6b35a5281c8003f9ea51a6ea36aac5104f39bfa3bee337e912a08c52b6689ac93fdbd507ffd234bd377d4ba1b514ee5335ca4e225c'),
(36, 'Mesnari', NULL, 'admin_toko', 1, 'Mesnari@gmail.com', 'Mesnari', 'Tanjung Bumi', NULL, 'scrypt:32768:8:1$g1zVgglx8JCnGZY9$e9bf9de99368f49b4b9c106a72402e46579827a72049830a756dcf8ddf8ee73a98ade66ef628522c8a98806eb4cc1425431272461cb333f836ca6b2b7b6342a5'),
(37, 'Azisah', NULL, 'admin_toko', 1, 'Azisah@gmail.com', 'Azisah', 'Tanjung Bumi', NULL, 'scrypt:32768:8:1$GbTQLQLT6A4ME6RK$139649ec386bc09d58f8e3657947ba54292bcf842d67a9f405edb21fad1b737df1a7d247e29735e2e76e44246a8397b882e8f179553d67a5fb80a967b7701f8b'),
(39, 'Siti Anisa', NULL, 'admin_toko', 1, 'SitiAnisa@gmail.com', 'Siti Anisa', 'Paseseh Tanjung Bumi', NULL, 'scrypt:32768:8:1$FGjRzwCKYr6OZuzt$fde27f90fcf6d9a296d9cfadd5b99d8ee6c455bc54eb00d88c02de5a9f842d98277a6d6dc14f338f0082f53452af514ae456f14be6ab01d63bd88ba281174b27'),
(40, 'Winda', NULL, 'admin_toko', 1, 'Winda@gmail.com', 'Winda', 'Paseseh Tanjung Bumi', NULL, 'scrypt:32768:8:1$vPalitHSAKxd1oX7$717e141cdf89922da41ed7971120f1767c1c6d7a321e37641100856719a3f48a5aa9a8eccf5c7261450ccd4e5ff9bbaa59be57c121feb1912722895e277302ce'),
(41, 'Hosnatun', NULL, 'admin_toko', 1, 'Hosnatun@gmail.com', 'Hosnatun', 'Tanjung Bumi', NULL, 'scrypt:32768:8:1$akfwPZapcyd7A2Ol$76cb97fd32ff3b3202491be4bd1666993841ee8c0b5b02b100de3d3038b065cc758a95cd49e8ab181da93c147a29ce6d9c8372b8a0428481eb1a08f97b44478d');

-- --------------------------------------------------------

--
-- Table structure for table `batik`
--

CREATE TABLE `batik` (
  `id` int(10) UNSIGNED NOT NULL,
  `nama_motif` varchar(255) DEFAULT NULL,
  `ukuran` varchar(255) DEFAULT NULL,
  `bahan_kain` varchar(255) DEFAULT NULL,
  `jenis_pewarnaan` varchar(255) DEFAULT NULL,
  `kualitas` varchar(255) DEFAULT NULL,
  `harga` int(11) DEFAULT NULL,
  `peruntukan` varchar(255) DEFAULT NULL,
  `warna_dominan` varchar(255) DEFAULT NULL,
  `deskripsi` text DEFAULT NULL,
  `image_url` varchar(255) DEFAULT NULL,
  `admin_id` int(10) UNSIGNED DEFAULT 1,
  `deskripsi_preprocessed` text DEFAULT NULL,
  `tokopedia_link` varchar(500) DEFAULT 'https://www.tokopedia.com/',
  `shopee_link` varchar(500) DEFAULT 'https://shopee.co.id/'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `batik`
--

INSERT INTO `batik` (`id`, `nama_motif`, `ukuran`, `bahan_kain`, `jenis_pewarnaan`, `kualitas`, `harga`, `peruntukan`, `warna_dominan`, `deskripsi`, `image_url`, `admin_id`, `deskripsi_preprocessed`, `tokopedia_link`, `shopee_link`) VALUES
(57, 'Sek buluh mata', '2.5 x 1', 'Katun primis', 'Sintetis', 'Halus', 1000000, 'Pakaian wanita, selendang, kain untuk acara spesial.', 'Warna-warni cerah.', 'Motif Sek buluh mata ukuran 2.5 x 1 menggunakan bahan Katun primis dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian wanita, selendang, kain untuk acara spesial. serta warna dominan Warna-warni cerah. dengan harga Rp1.000.000 ', 'Sek_bulu_Mata.png', 8, 'motif sek buluh mata ukuran 2.5 x 1 menggunakan bahan katun primis dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian wanita selendang kain untuk acara spesial. serta warna dominan warna-warni cerah. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(60, 'Sabut', '2.5 x 1', 'Katun primis', 'Sintetis', 'Halus', 1000000, 'Pakaian sehari-hari.', 'Coklat, Kuning Tua, Hitam.', 'Motif Sabut ukuran 2.5 x 1 menggunakan bahan Katun primis dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian sehari-hari. serta warna dominan Coklat, Kuning Tua, Hitam. dengan harga Rp1.000.000 ', 'Sabut.png', 8, 'motif sabut ukuran 2.5 x 1 menggunakan bahan katun primis dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian sehari-hari. serta warna dominan coklat kuning tua hitam. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(61, 'Carcenah', '2.5 x 1', 'Katun primis', 'Sintetis', 'Halus', 1000000, 'Pakaian sehari-hari, kain untuk bekerja.', 'Warna-warni cerah dalam pola yang rapat.', 'Motif Carcenah ukuran 2.5 x 1 menggunakan bahan Katun primis dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian sehari-hari, kain untuk bekerja. serta warna dominan Warna-warni cerah dalam pola yang rapat. dengan harga Rp1.000.000 ', 'cercenah.png', 8, 'motif carcenah ukuran 2.5 x 1 menggunakan bahan katun primis dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian sehari-hari kain untuk bekerja. serta warna dominan warna-warni cerah dalam pola yang rapat. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(62, 'Membeh', '2.5 x 1', 'Katun primis', 'Sintetis', 'Halus', 1500000, 'Digunakan oleh keluarga atau kerabat dekat pencipta, atau sebagai koleksi.', 'Sesuai dengan palet warna khas sang pembatik, umumnya warna berani.', 'Motif Membeh ukuran 2.5 x 1 menggunakan bahan Katun primis dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Digunakan oleh keluarga atau kerabat dekat pencipta, atau sebagai koleksi. serta warna dominan Sesuai dengan palet warna khas sang pembatik, umumnya warna berani. dengan harga Rp1.500.000 ', 'Membeh.png', 8, 'motif membeh ukuran 2.5 x 1 menggunakan bahan katun primis dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan digunakan oleh keluarga atau kerabat dekat pencipta atau sebagai koleksi. serta warna dominan sesuai dengan palet warna khas sang pembatik umumnya warna berani. dengan harga rp1.500.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(63, 'Lemar', '2.5 x 1', 'Katun primis', 'Sintetis', 'Halus', 1000000, 'Pakaian untuk acara kumpul keluarga atau komunitas.', 'Dominan Hijau, Kuning, dengan latar warna kontras.', 'Motif Lemar ukuran 2.5 x 1 menggunakan bahan Katun primis dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian untuk acara kumpul keluarga atau komunitas. serta warna dominan Dominan Hijau, Kuning, dengan latar warna kontras. dengan harga Rp1.000.000 ', 'Lemar.jpg', 8, 'motif lemar ukuran 2.5 x 1 menggunakan bahan katun primis dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian untuk acara kumpul keluarga atau komunitas. serta warna dominan dominan hijau kuning dengan latar warna kontras. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(64, 'Tasik Melaya', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Acara semi-formal.', 'Seringkali warna pastel yang diadaptasi ke palet Madura yang lebih cerah.', 'Motif Tasik Melaya ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Acara semi-formal. serta warna dominan Seringkali warna pastel yang diadaptasi ke palet Madura yang lebih cerah. dengan harga Rp1.000.000 ', 'Tasik_Mala.png', 9, 'motif tasik melaya ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan acara semi-formal. serta warna dominan seringkali warna pastel yang diadaptasi ke palet madura yang lebih cerah. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(65, 'Elfi Ramok', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Pakaian pesanan khusus, koleksi pribadi.', 'Sesuai permintaan pemesan, seringkali modern dan cerah.', 'Motif Elfi Ramok ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian pesanan khusus, koleksi pribadi. serta warna dominan Sesuai permintaan pemesan, seringkali modern dan cerah. dengan harga Rp1.000.000 ', 'elfi_ramok.png', 9, 'motif elfi ramok ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian pesanan khusus koleksi pribadi. serta warna dominan sesuai permintaan pemesan seringkali modern dan cerah. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(66, 'Jagat', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Kain panjang untuk acara resmi.', 'Beragam warna yang mengisi berbagai bidang motif.', 'Motif Jagat ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Kain panjang untuk acara resmi. serta warna dominan Beragam warna yang mengisi berbagai bidang motif. dengan harga Rp1.000.000 ', 'jagat.png', 9, 'motif jagat ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan kain panjang untuk acara resmi. serta warna dominan beragam warna yang mengisi berbagai bidang motif. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(67, 'Pecah Batu', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Pakaian kerja atau sehari-hari.', 'Warna tanah seperti merah bata, coklat, abu-abu.', 'Motif Pecah Batu ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian kerja atau sehari-hari. serta warna dominan Warna tanah seperti merah bata, coklat, abu-abu. dengan harga Rp1.000.000 ', 'pecah_batu.png', 9, 'motif pecah batu ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian kerja atau sehari-hari. serta warna dominan warna tanah seperti merah bata coklat abu-abu. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(68, 'Batu Bata', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Pakaian sehari-hari.', 'Merah bata, Coklat.', 'Motif Batu Bata ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian sehari-hari. serta warna dominan Merah bata, Coklat. dengan harga Rp1.000.000 ', 'Batu_bata.png', 9, 'motif batu bata ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian sehari-hari. serta warna dominan merah bata coklat. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(69, 'Lentrek', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Pakaian sehari-hari, acara keluarga.', 'Hijau, Merah, Kuning.', 'Motif Lentrek ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian sehari-hari, acara keluarga. serta warna dominan Hijau, Merah, Kuning. dengan harga Rp2.000.000 ', 'Lentrek.png', 11, 'motif lentrek ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian sehari-hari acara keluarga. serta warna dominan hijau merah kuning. dengan harga rp2.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(70, 'Ojok Lali', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Dipakai sebagai pengingat diri, bisa untuk acara apapun.', 'Beragam, seringkali dengan isen tulisan atau simbol.', 'Motif Ojo Lali ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Dipakai sebagai pengingat diri, bisa untuk acara apapun. serta warna dominan Beragam, seringkali dengan isen tulisan atau simbol. dengan harga Rp1.000.000 ', 'Ojok_lali.png', 11, 'motif ojo lali ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan dipakai sebagai pengingat diri bisa untuk acara apapun. serta warna dominan beragam seringkali dengan isen tulisan atau simbol. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(71, 'Geje sekereng', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Pakaian pria.', 'Warna kontras dan tajam, seperti Merah dan Hitam.', 'Motif Geje sekereng ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian pria.. serta warna dominan Warna kontras dan tajam, seperti Merah dan Hitam. dengan harga Rp2.000.000 ', 'Geje_sekereng.png', 11, 'motif geje sekereng ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian pria.. serta warna dominan warna kontras dan tajam seperti merah dan hitam. dengan harga rp2.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(72, 'Sisik Ikan', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Umum dipakai masyarakat pesisir, untuk sehari-hari atau upacara laut.', 'Biru, Hijau, Kuning, Perak.', 'Motif Sisik Ikan ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Umum dipakai masyarakat pesisir, untuk sehari-hari atau upacara laut. serta warna dominan Biru, Hijau, Kuning, Perak. dengan harga Rp2.000.000 ', 'Sisik_ikan.png', 11, 'motif sisik ikan ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan umum dipakai masyarakat pesisir untuk sehari-hari atau upacara laut. serta warna dominan biru hijau kuning perak. dengan harga rp2.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(73, 'Getoge', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Untuk upacara kehamilan, atau sebagai hadiah dengan doa baik.', 'Hijau, Kuning, Putih.', 'Motif Getoge ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan MUntuk upacara kehamilan, atau sebagai hadiah dengan doa baik. serta warna dominan Hijau, Kuning, Putih. dengan harga Rp2.000.000 ', 'Getoge.png', 11, 'motif getoge ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan muntuk upacara kehamilan atau sebagai hadiah dengan doa baik. serta warna dominan hijau kuning putih. dengan harga rp2.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(84, 'Kembang kopi cokeh', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Umumnya sebagai pengisi bidang pada motif utama.', 'Menyesuaikan motif utama, biasanya warna kontras.', 'Motif Kembang kopi cokeh ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Umumnya sebagai pengisi bidang pada motif utama. serta warna dominan Menyesuaikan motif utama, biasanya warna kontras. dengan harga Rp1.000.000 ', 'Kembang_kopi_Cokeh.png', 33, 'motif kembang kopi cokeh ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan umumnya sebagai pengisi bidang pada motif utama. serta warna dominan menyesuaikan motif utama biasanya warna kontras. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(85, 'Kembang kopi peji', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Acara sosial, hajatan, pakaian sehari-hari.', 'Merah, Hijau, Coklat.', 'Motif Kembang kopi peji ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Acara sosial, hajatan, pakaian sehari-hari. serta warna dominan Merah, Hijau, Coklat. dengan harga Rp1.000.000 ', 'Kembang_kopi_Peji.png', 33, 'motif kembang kopi peji ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan acara sosial hajatan pakaian sehari-hari. serta warna dominan merah hijau coklat. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(86, 'Kembang kopi', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Acara sosial, hajatan, pakaian sehari-hari.', 'Merah, Hijau, Biru (khas Madura), kadang ada unsur coklat.', 'Motif Kembang kopi ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Acara sosial, hajatan, pakaian sehari-hari. serta warna dominan Merah, Hijau, Biru (khas Madura), kadang ada unsur coklat. dengan harga Rp1.000.000 ', 'Kembang_kopi.png', 33, 'motif kembang kopi ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan acara sosial hajatan pakaian sehari-hari. serta warna dominan merah hijau biru khas madura kadang ada unsur coklat. dengan harga rp1.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(87, 'Kembang Ompai', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Pakaian wanita, selendang.', 'Warna-warni cerah dengan latar gelap (hitam/biru tua).', 'Motif Kembang Ompai ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian wanita, selendang. serta warna dominan Warna-warni cerah dengan latar gelap (hitam/biru tua). dengan harga Rp2.000.000 ', 'kembang_ompai.png', 33, 'motif kembang ompai ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian wanita selendang. serta warna dominan warna-warni cerah dengan latar gelap hitam biru tua . dengan harga rp2.000.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(88, 'oget', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2500000, 'Pakaian sehari-hari, acara non-formal.', 'Merah, Kuning, Biru.', 'Motif Oget ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian sehari-hari, acara non-formal. serta warna dominan Merah, Kuning, Biru. dengan harga Rp2.500.000 ', 'oget.png', 33, 'motif oget ukuran 2.5 x 1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian sehari-hari acara non-formal. serta warna dominan merah kuning biru. dengan harga rp2.500.000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(100, 'Cengrat', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Umumnya sebagai isen-isen.', 'Menyesuaikan warna utama.', 'Motif Cengrat ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Umumnya sebagai isen-isen. serta warna dominan Menyesuaikan warna utama. dengan harga Rp2.000.000 ', '20260307152907342099_Cengrat.png', 35, 'motif cengrat ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan umumnya sebagai isen-isen. serta warna dominan menyesuaikan warna utama. dengan harga rp2000000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(101, 'Koceng Renduh', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Pakaian santai, di rumah.', 'Warna-warni yang lembut dan tenang.', 'Motif Koceng Renduh ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian santai, di rumah. serta warna dominan Warna-warni yang lembut dan tenang. dengan harga Rp2.000.000 ', '20260307153329900746_Koceng_Renduh.png', 35, 'motif koceng renduh ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian santai, di rumah. serta warna dominan warna-warni yang lembut dan tenang. dengan harga rp2000000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(102, 'Panji Susi', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1500000, 'Pakaian pesanan khusus, acara pribadi.', 'Sesuai pesanan, seringkali cerah dan mewah.', 'Motif Panji Susi ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian pesanan khusus, acara pribadi. serta warna dominan Sesuai pesanan, seringkali cerah dan mewah. dengan harga Rp1.500.000 ', '20260307153947334493_Panji_Susi.png', 35, 'motif panji susi ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian pesanan khusus, acara pribadi. serta warna dominan sesuai pesanan, seringkali cerah dan mewah. dengan harga rp1500000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(103, 'Sekoh Bujel', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Kain panjang atau sarung.', 'Coklat, Hitam.', 'Motif Sekoh Bujel ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Kain panjang atau sarung. serta warna dominan Coklat, Hitam. dengan harga Rp2.000.000 ', '20260307154739753028_Sekoh_Bujel.png', 35, 'motif sekoh bujel ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan kain panjang atau sarung. serta warna dominan coklat, hitam. dengan harga rp2000000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(104, 'Ayam Teratai', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 2000000, 'Pakaian pria untuk acara resmi atau hajatan.', 'Merah, Hitam, Kuning, dengan unsur warna Teratai (pink, ungu).', 'Motif Ayam Teratai ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Halus dengan peruntukan Pakaian pria untuk acara resmi atau hajatan. serta warna dominan Merah, Hitam, Kuning, dengan unsur warna Teratai (pink, ungu). dengan harga Rp2.000.000 ', '20260307155101986309_Ayam_Teratai.png', 35, 'motif ayam teratai ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan pakaian pria untuk acara resmi atau hajatan. serta warna dominan merah, hitam, kuning, dengan unsur warna teratai pink, ungu . dengan harga rp2000000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(105, 'Tesate', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 500000, 'Pakaian untuk acara formal dan spiritual.', 'Merah muda, Ungu, Putih, dengan latar Biru atau Hijau.', 'Motif Tesate ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Pakaian untuk acara formal dan spiritual. serta warna dominan Merah muda, Ungu, Putih, dengan latar Biru atau Hijau. dengan harga Rp500.000 ', '20260308055418320801_Tesate.png', 36, 'motif tesate ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan pakaian untuk acara formal dan spiritual. serta warna dominan merah muda, ungu, putih, dengan latar biru atau hijau. dengan harga rp500000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(106, 'Akar Rumput', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 500000, 'Pakaian sehari-hari', 'Hijau, Coklat, Hitam', 'Motif Akar Rumput ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Pakaian sehari-hari, simbol kerendahan hati. serta warna dominan Hijau, Coklat, Hitam. dengan harga Rp500.000 ', '20260308060202031358_Akar_Rumput.png', 36, 'motif akar rumput ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari, simbol kerendahan hati. serta warna dominan hijau, coklat, hitam. dengan harga rp500000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(107, 'Bicabih', '2.5 x 1', 'Katun prima', 'Alami', 'Sedang', 500000, 'Pakaian sehari-hari bagi nelayan atau masyarakat pesisir.', 'Biru laut, Hijau, warna pasir (krem, kuning).', 'Motif Bicabih ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Alami menghasilkan kualitas Sedang dengan peruntukan Pakaian sehari-hari bagi nelayan atau masyarakat pesisir. serta warna dominan Biru laut, Hijau, warna pasir (krem, kuning). dengan harga Rp500.000 ', '20260308062529997904_Bicabih.png', 36, 'motif bicabih ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan alami menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari bagi nelayan atau masyarakat pesisir. serta warna dominan biru laut, hijau, warna pasir krem, kuning . dengan harga rp500000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(108, 'Dipadi', '2.5 x 1', 'Katun prima', 'Alami', 'Sedang', 600000, 'Upacara adat (syukuran panen), hajatan, pakaian sehari-hari.', 'Kuning, Hijau, Coklat.', 'Motif Dipadi ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Alami menghasilkan kualitas Sedang dengan peruntukan Upacara adat (syukuran panen), hajatan, pakaian sehari-hari. serta warna dominan Kuning, Hijau, Coklat. dengan harga Rp600.000 ', '20260308063837352904_Dipadi.png', 36, 'motif dipadi ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan alami menghasilkan kualitas sedang dengan peruntukan upacara adat syukuran panen, hajatan, pakaian sehari-hari. serta warna dominan kuning, hijau, coklat. dengan harga rp600000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(110, 'Piramida', '2.5 x 1', 'Katun prima', 'Alami', 'Sedang', 700000, 'Pakaian untuk acara formal, sebagai simbol harapan.', 'Beragam warna kontras.', 'Motif Piramida ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Alami menghasilkan kualitas Sedang dengan peruntukan Pakaian untuk acara formal, sebagai simbol harapan. serta warna dominan Beragam warna kontras. dengan harga Rp700.000 ', '20260308064803128144_Piramida.png', 37, 'motif piramida ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan alami menghasilkan kualitas sedang dengan peruntukan pakaian untuk acara formal, sebagai simbol harapan. serta warna dominan beragam warna kontras. dengan harga rp700000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(111, 'Okel', '2.5 x 1', 'Katun prima', 'Alami', 'Sedang', 600000, 'Pakaian kasual, untuk anak muda.', 'Warna-warni cerah.', 'Motif Okel ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Alami menghasilkan kualitas Sedang dengan peruntukan Pakaian kasual, untuk anak muda. serta warna dominan Warna-warni cerah. dengan harga Rp600.000 ', '20260308065047343993_Okel.png', 37, 'motif okel ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan alami menghasilkan kualitas sedang dengan peruntukan pakaian kasual, untuk anak muda. serta warna dominan warna-warni cerah. dengan harga rp600000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(112, 'Tabuk Manok', '2.5 x 1', 'Katun prima', 'Alami', 'Sedang', 500000, 'Pakaian pria.', 'Merah, Hitam, Kuning.', 'Motif Tabuk Manok ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Alami menghasilkan kualitas Sedang dengan peruntukan Dipakai pria. serta warna dominan Merah, Hitam, Kuning. dengan harga Rp500.000 ', '20260308065345566926_Tabuk_Manok.png', 37, 'motif tabuk manok ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan alami menghasilkan kualitas sedang dengan peruntukan dipakai pria. serta warna dominan merah, hitam, kuning. dengan harga rp500000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(113, 'Padi Kepak', '2.5 x 1', 'Katun prima', 'Alami', 'Sedang', 500000, 'Dipakai oleh orang tua.', 'Kuning, Hijau.', 'Motif Padi Kepak ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Alami menghasilkan kualitas Sedang dengan peruntukan Dipakai oleh orang tua atau sebagai nasihat. serta warna dominan Kuning, Hijau. dengan harga Rp500.000 ', '20260308071117050953_Padi_Kepak.png', 37, 'motif padi kepak ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan alami menghasilkan kualitas sedang dengan peruntukan dipakai oleh orang tua atau sebagai nasihat. serta warna dominan kuning, hijau. dengan harga rp500000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(114, 'Akar Pohon', '2.5 x 1', 'Katun prima', 'Alami', 'Sedang', 800000, 'Pakaian sehari-hari', 'Coklat, Hitam', 'Motif Akar Pohon ukuran 2.5 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Alami menghasilkan kualitas Sedang dengan peruntukan Pakaian sehari-hari, simbol keteguhan. serta warna dominan Coklat, Hitam. dengan harga Rp800.000 ', '20260308071356641508_Akar_Pohon.png', 37, 'motif akar pohon ukuran 2.5x1 menggunakan bahan katun prima dengan teknik pewarnaan alami menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari, simbol keteguhan. serta warna dominan coklat, hitam. dengan harga rp800000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(115, 'Ramok', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Sebagai isen-isen atau motif utama yang abstrak.', 'Beragam warna.', 'Motif Ramok ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Sebagai isen-isen atau motif utama yang abstrak. serta warna dominan Beragam warna. dengan harga Rp250.000 ', '20260309033326799527_Ramok.png', 39, 'motif ramok ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan sebagai isen-isen atau motif utama yang abstrak. serta warna dominan beragam warna. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(116, 'Boyo', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Motif yang kuat, jarang dipakai umum.', 'Hijau Tua, Coklat, Hitam.', 'Motif Boyo ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Motif yang kuat, jarang dipakai umum. serta warna dominan Hijau Tua, Coklat, Hitam. dengan harga Rp250.000 ', '20260309034009124064_Boyo.png', 39, 'motif boyo ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan motif yang kuat, jarang dipakai umum. serta warna dominan hijau tua, coklat, hitam. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(117, 'Angsa', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Pakaian sehari-hari', 'Warna dasar Kuning,hitam dan biru', 'Motif Angsa ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Pakaian sehari-hari. serta warna dominan Warna dasar Kuning,hitam dan biru. dengan harga Rp250.000 ', '20260309040852278356_Angsa.png', 39, 'motif angsa ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari. serta warna dominan warna dasar kuning, hitam dan biru. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(118, 'Burung Merak', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 500000, 'pakaian sehari-hari, acara formal', 'Warna putih krem sebagai latar,keabu-abuan dan aksen merah marun', 'Motif Sokoh Ajem ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan pakaian sehari-hari, acara formal. serta warna dominan Warna putih krem sebagai latar,keabu-abuan dan aksen merah marun. dengan harga Rp250.000 ', '20260309041928870208_Burung_Merak.png', 39, 'motif sokoh ajem ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari, acara formal. serta warna dominan warna putih krem sebagai latar, keabu-abuan dan aksen merah marun. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(119, 'Kura-kura', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 500000, 'Pakaian sehari-hari,kado kelahiran', 'Biru Dongker,Merah,putih,coklat tua', 'Motif Kura-kura ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Pakaian sehari-hari,kado kelahiran. serta warna dominan Biru Dongker,Merah,putih,coklat tua. dengan harga Rp500.000 ', '20260309042735809546_Kura-kura.png', 39, 'motif kura-kura ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari, kado kelahiran. serta warna dominan biru dongker, merah, putih, coklat tua. dengan harga rp500000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(120, 'Bulu ayam', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Pakaian sehari-hari.', 'Hitam, Merah dan biru', 'Motif Bulu ayam ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Pakaian sehari-hari. serta warna dominan Hitam, Merah dan biru. dengan harga Rp  Rp250.000 ', '20260309043338402129_Buluh_Ajem.png', 40, 'motif bulu ayam ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari. serta warna dominan hitam, merah dan biru. dengan harga rp rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(121, 'Jarum Pentol', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Dipakai sehari-hari.', 'Warna-warni kecil dan cerah.', 'Motif Jarum Pentol ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Dipakai sehari-hari. serta warna dominan Warna-warni kecil dan cerah. dengan harga Rp250.000 ', '20260309043620013461_Jarum_Pentol.png', 40, 'motif jarum pentol ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan dipakai sehari-hari. serta warna dominan warna-warni kecil dan cerah. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(122, 'Benang Sari', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Busana Fashion Wanita,Koleksi Casual Trendy', 'Kuning Cerah,Putih,dan hitam', 'Motif Benang Sari ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Busana Fashion Wanita,Koleksi Casual Trendy. serta warna dominanKuning Cerah,Putih,dan hitam. dengan harga Rp250.000 ', '20260309044319446337_Benang_Sari.png', 40, 'motif benang sari ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan busana fashion wanita, koleksi casual trendy. serta warna dominankuning cerah, putih, dan hitam. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(123, 'Re Sere', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Pakaian sehari-hari, selendang.', 'Hijau, Kuning.', 'Motif Re Sere ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Pakaian sehari-hari, selendang. serta warna dominan Hijau, Kuning. dengan harga Rp250.000 ', '20260309044631457570_Re_Sere.png', 40, 'motif re sere ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan pakaian sehari-hari, selendang. serta warna dominan hijau, kuning. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(124, 'Kecambe', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Untuk upacara kehamilan, atau sebagai hadiah.', 'Putih,Merah,Biru', 'Motif Kecambe ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Untuk upacara kehamilan, atau sebagai hadiah. serta warna dominan Hijau muda, Putih, Kuning. dengan harga Rp250.000 ', '20260309050241607247_Kecambe.png', 40, 'motif kecambe ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan untuk upacara kehamilan, atau sebagai hadiah. serta warna dominan hijau muda, putih, kuning. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(125, 'Bejid', '2.5 x 1', 'Katun prima', 'Sintetis', 'Halus', 1000000, 'Kain koleksi, digunakan pada acara pameran atau sebagai pusaka keluarga.', 'Warna klasik yang matang seperti Sogan, Merah Tua, dan Biru Indigo.', 'Motif Bejid ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas halus dengan peruntukan Kain koleksi, digunakan pada acara pameran atau sebagai pusaka keluarga. serta warna dominan Warna klasik yang matang seperti Sogan, Merah Tua, dan Biru Indigo. dengan harga Rp1.000.000 ', '20260309051337463929_Wajid.jpeg', 41, 'motif bejid ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas halus dengan peruntukan kain koleksi, digunakan pada acara pameran atau sebagai pusaka keluarga. serta warna dominan warna klasik yang matang seperti sogan, merah tua, dan biru indigo. dengan harga rp1000000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(126, 'Cong cong', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 300000, 'Pakaian Semi-Formal,Busana Harian', 'Putih atau Krem Terang', 'Motif Cong cong ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Kasar dengan peruntukan Pakaian Semi-Formal,Busana Harian. serta warna dominan Putih atau Krem Terang. dengan harga Rp  Rp300.000', '20260309052234009040_Cong_cong.png', 41, 'motif cong cong ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas kasar dengan peruntukan pakaian semi-formal, busana harian. serta warna dominan putih atau krem terang. dengan harga rp rp300000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(127, 'Panji lekok', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 300000, 'Busana Semi-Formal dan Formal,Pakaian Kerja Berkarakter', 'Biru dongker,Warna Alam,Merah Bata', 'Motif Panji lekok ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Busana Semi-Formal dan Formal,Pakaian Kerja Berkarakter. serta warna dominan Biru dongker,Warna Alam,Merah Bata. dengan harga Rp300.000 ', '20260309053024700272_Panji_lekok.png', 41, 'motif panji lekok ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan busana semi-formal dan formal, pakaian kerja berkarakter. serta warna dominan biru dongker, warna alam, merah bata. dengan harga rp300000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(128, 'Melati korek', '2.5 x 1', 'Katun prima', 'Sintetis', 'Kasar', 150000, 'Pakaian sehari-hari.', 'Beragam warna.', 'Motif Melati Korek ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Kasar dengan peruntukan Pakaian sehari-hari. serta warna dominan Beragam warna. dengan harga Rp150.000 ', '20260309053443053385_Melati_korek.png', 41, 'motif melati korek ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas kasar dengan peruntukan pakaian sehari-hari. serta warna dominan beragam warna. dengan harga rp150000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(129, 'Beras Tumpah', '2.5 x 1', 'Katun prima', 'Sintetis', 'Kasar', 200000, 'Pakaian Kasual,Formal,Busana Harian', 'Kuning Kunyit,Putih dan Hitam', 'Motif Beras Tumpah ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Kasar dengan peruntukan Umum Pakaian Kasual,Formal,Busana Harian. serta warna dominan Kuning Kunyit,Putih dan Hitam. dengan harga Rp  Rp200.000 ', '20260309054215462460_Beras_Tumbah.png', 41, 'motif beras tumpah ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas kasar dengan peruntukan umum pakaian kasual, formal, busana harian. serta warna dominan kuning kunyit, putih dan hitam. dengan harga rp rp200000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(130, 'Ikan', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Seragam,Busana Casual & Semi-Formal', 'Biru Tua,Merah Bata,kuning dan putih', 'Motif Ikan ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas Sedang dengan peruntukan Umum Pakaian Seragam,Busana Casual & Semi-Formal. serta warna dominan Biru Tua,Merah Bata,kuning dan putih. dengan harga Rp250.000 ', '20260309055216598273_Ikan.png', 10, 'motif ikan ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan umum pakaian seragam, busana casual semi-formal. serta warna dominan biru tua, merah bata, kuning dan putih. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(131, 'Rumput Laut', '2.5 x 1', 'Katun prima', 'Sintetis', 'Sedang', 250000, 'Busana Semi-Formal', 'Putih,Biru Dongker,Kuning', 'Motif Rumput Laut ukuran 2.25 x 1 menggunakan bahan Katun prima dengan teknik pewarnaan Sintetis menghasilkan kualitas sedang dengan peruntukan Umum Pakaian Busana Semi-Formal. serta warna dominan Putih,Biru Dongker,Kuning. dengan harga Rp250.000 ', '20260309055918426019_Rumput_Laut.png', 10, 'motif rumput laut ukuran 2.25x1 menggunakan bahan katun prima dengan teknik pewarnaan sintetis menghasilkan kualitas sedang dengan peruntukan umum pakaian busana semi-formal. serta warna dominan putih, biru dongker, kuning. dengan harga rp250000', 'https://www.tokopedia.com/', 'https://shopee.co.id/'),
(132, 'Burung Jodoh', '2.5 x 1', 'Sutra', 'Alami', 'Halus', 3000000, 'Busana Pengantin atau Hantaran', 'Cokelat Tua atau Hitam,Merah,Kuning Emas,Biru Dongker', 'Motif Burung Jodoh ukuran 2.5 x 1 menggunakan bahan Sutra dengan teknik pewarnaan Alami menghasilkan kualitas Halus dengan peruntukan Busana Pengantin atau Hantaran. serta warna dominan Cokelat Tua atau Hitam,Merah,Kuning Emas,Biru Dongker. dengan harga Rp  Rp3.000.000 ', '20260309060815226022_Burung_Jodoh.jpeg', 10, 'motif burung jodoh ukuran 2.5x1 menggunakan bahan sutra dengan teknik pewarnaan alami menghasilkan kualitas halus dengan peruntukan busana pengantin atau hantaran. serta warna dominan cokelat tua atau hitam, merah, kuning emas, biru dongker. dengan harga rp rp3000000', 'https://www.tokopedia.com/', 'https://shopee.co.id/');

-- --------------------------------------------------------

--
-- Table structure for table `evaluations`
--

CREATE TABLE `evaluations` (
  `id` int(10) UNSIGNED NOT NULL,
  `query` varchar(255) NOT NULL,
  `ap_score` float DEFAULT 0,
  `num_relevant_items` int(11) DEFAULT 0,
  `num_non_relevant_items` int(11) DEFAULT 0,
  `evaluated_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `batik_id` int(10) UNSIGNED DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `evaluations`
--

INSERT INTO `evaluations` (`id`, `query`, `ap_score`, `num_relevant_items`, `num_non_relevant_items`, `evaluated_at`, `batik_id`) VALUES
(971, 'kembang sintetis', 0.8875, 4, 0, '2026-03-04 13:23:55', NULL),
(975, 'sintetis', 1, 10, 0, '2026-03-04 13:27:38', NULL),
(977, 'oget', 1, 1, 51, '2026-04-09 00:36:53', NULL),
(980, 'Sek buluh mata', 1, 1, 51, '2026-04-09 00:36:51', NULL),
(981, 'Sabut', 1, 1, 51, '2026-04-09 00:36:51', NULL),
(982, 'Carcenah', 1, 1, 51, '2026-04-09 00:36:51', NULL),
(983, 'Membeh', 1, 1, 51, '2026-04-09 00:36:51', NULL),
(984, 'Lemar', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(985, 'Tasik Melaya', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(986, 'Elfi Ramok', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(987, 'Jagat', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(988, 'Pecah Batu', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(989, 'Batu Bata', 1, 2, 50, '2026-04-09 00:36:52', NULL),
(990, 'Ikan', 1, 4, 48, '2026-04-09 00:36:52', NULL),
(991, 'Rumput Laut', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(992, 'Burung Jodoh', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(993, 'Lentrek', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(994, 'Ojok Lali', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(995, 'Geje sekereng', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(996, 'Sisik Ikan', 1, 1, 51, '2026-04-09 00:36:52', NULL),
(997, 'Getoge', 1, 1, 51, '2026-04-09 00:36:53', NULL),
(998, 'Kembang kopi cokeh', 1, 1, 51, '2026-04-09 00:36:53', NULL),
(999, 'Kembang kopi peji', 1, 1, 51, '2026-04-09 00:36:53', NULL),
(1000, 'Kembang kopi', 1, 3, 49, '2026-04-09 00:36:53', NULL),
(1001, 'Kembang Ompai', 1, 1, 51, '2026-04-09 00:36:53', NULL),
(1003, 'Cengrat', 1, 1, 51, '2026-04-09 00:36:53', NULL),
(1004, 'Koceng Renduh', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1005, 'Panji Susi', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1006, 'Sekoh Bujel', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1007, 'Ayam Teratai', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1008, 'Tesate', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1009, 'Akar Rumput', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1010, 'Bicabih', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1011, 'Dipadi', 1, 2, 50, '2026-04-09 00:36:54', NULL),
(1012, 'Piramida', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1013, 'Okel', 0.5, 2, 50, '2026-04-09 00:36:54', NULL),
(1014, 'Tabuk Manok', 1, 1, 51, '2026-04-09 00:36:54', NULL),
(1015, 'Padi Kepak', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1016, 'Akar Pohon', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1017, 'Ramok', 1, 2, 50, '2026-04-09 00:36:55', NULL),
(1018, 'Boyo', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1019, 'Angsa', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1020, 'Burung Merak', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1021, 'Kura-kura', 1, 52, 0, '2026-04-09 00:36:55', NULL),
(1022, 'Bulu ayam', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1023, 'Jarum Pentol', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1024, 'Benang Sari', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1025, 'Re Sere', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1026, 'Kecambe', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1027, 'Bejid', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1028, 'Cong cong', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1029, 'Panji lekok', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1030, 'Melati korek', 1, 1, 51, '2026-04-09 00:36:55', NULL),
(1031, 'Beras Tumpah', 1, 1, 51, '2026-04-09 00:36:56', NULL),
(1032, 'Bunga kembang tanjung', 0.916667, 3, 49, '2026-04-15 00:22:36', NULL),
(1033, 'Batik Tanjung Bumi untuk koleksi', 0.642857, 3, 49, '2026-04-15 00:22:53', NULL),
(1035, 'sisik naga warna merah', 0.783333, 5, 47, '2026-04-15 00:23:33', NULL),
(1037, 'Batik Gentongan motif burung biru', 0.705159, 6, 46, '2026-04-15 00:23:51', NULL),
(1039, 'Batik tulis halus cokelat sogan', 0.809524, 3, 49, '2026-04-15 00:23:08', NULL),
(1041, 'Batik eksklusif untuk pernikahan', 1, 1, 51, '2026-04-13 01:43:55', NULL),
(1043, 'Kain katun primis motif klasik', 0.726091, 8, 44, '2026-04-13 01:44:52', NULL),
(1044, 'Motif serat kayu Tanjung Bumi', 0.805556, 3, 49, '2026-04-13 01:46:21', NULL),
(1045, 'Batik pesisiran warna cerah', 0.715533, 7, 45, '2026-04-13 01:45:47', NULL),
(1046, 'Batik tulis merah motif flora', 0.805556, 3, 49, '2026-04-13 01:48:23', NULL),
(1047, 'Motif abstrak warna sogan', 0.82602, 7, 45, '2026-04-15 11:35:58', NULL),
(1049, 'Batik tulis Madura motif burung', 0.909354, 7, 45, '2026-04-15 11:36:27', NULL),
(1050, 'Kain gentongan warna gelap', 0.873639, 7, 45, '2026-04-15 11:36:56', NULL),
(1051, 'Batik murah bahan katun', 0.69619, 5, 47, '2026-04-15 11:37:14', NULL),
(1052, 'Batik motif biota laut biru', 0.822768, 8, 44, '2026-04-15 11:41:59', NULL),
(1054, 'Batik tulis motif naga hijau', 0.804167, 4, 48, '2026-04-09 02:40:10', NULL),
(1057, 'Kain panjang motif tumpal', 0.804167, 4, 48, '2026-04-09 02:48:52', NULL),
(1058, 'Batik Gentongan asli Bangkalan', 0.75, 2, 50, '2026-04-09 02:49:59', NULL),
(1059, 'Motif kembang setaman warna pink', 0.804167, 4, 48, '2026-04-09 02:51:03', NULL),
(1060, 'Batik sutra motif burung hong', 0.679167, 4, 48, '2026-04-09 02:59:19', NULL),
(1062, 'Batik warna hitam motif simetris', 0.569577, 6, 46, '2026-04-09 05:58:29', NULL),
(1065, 'Kain sarung batik tulis', 0.833333, 2, 50, '2026-04-09 05:59:21', NULL),
(1066, 'Batik motif daun warna kuning', 0.552381, 5, 47, '2026-04-09 06:00:25', NULL),
(1067, 'Batik tulis halus motif parang', 0.679167, 4, 48, '2026-04-09 06:01:22', NULL),
(1068, 'Batik Tanjung Bumi motif klasik', 0.420635, 3, 49, '2026-04-09 06:02:07', NULL),
(1069, 'Motif sisik naga warna hitam', 0.81, 5, 47, '2026-04-14 02:35:59', NULL),
(1072, 'Batik tulis sutra alam', 0.639286, 5, 47, '2026-04-14 02:35:40', NULL),
(1073, 'Batik gentongan motif tumbuhan', 0.729167, 4, 48, '2026-04-14 02:35:17', NULL),
(1076, 'Kain batik tulis warna indigo', 0.876667, 5, 47, '2026-04-14 02:34:55', NULL),
(1078, 'Batik madura warna sogan klasik', 0.817857, 6, 46, '2026-04-14 02:36:27', NULL),
(1079, 'Batik tulis murah harian', 0.759524, 5, 47, '2026-04-14 02:39:50', NULL),
(1080, 'Motif bunga warna merah muda', 0.668333, 5, 47, '2026-04-14 02:43:07', NULL),
(1081, 'Kain batik tulis motif kawung', 0.804167, 4, 48, '2026-04-14 02:45:46', NULL),
(1083, 'Batik tanjung bumi bahan katun', 0.679167, 4, 48, '2026-04-14 02:50:52', NULL),
(1084, 'Batik tulis kombinasi warna', 0.80102, 7, 45, '2026-04-14 02:54:21', NULL),
(1086, 'Batik gentongan warna maroon', 0.741667, 5, 47, '2026-04-14 03:03:51', NULL),
(1088, 'Kain sutra motif merak', 0.804167, 4, 48, '2026-04-09 23:09:26', NULL),
(1089, 'Batik tulis eksklusif bangkalan', 0.666667, 2, 50, '2026-04-09 23:21:13', NULL),
(1090, 'Kain batik untuk pria', 0.805556, 3, 49, '2026-04-09 23:28:57', NULL),
(1093, 'Batik warna warni motif cerah', 0.78619, 5, 47, '2026-04-09 23:29:31', NULL),
(1094, 'Kain batik tulis warna biru tua', 0.82602, 7, 45, '2026-04-14 03:38:27', NULL),
(1095, 'Batik tulis sutra eksklusif', 0.642857, 2, 50, '2026-04-09 23:52:44', NULL),
(1096, 'Motif kembang warna cokelat', 0.811111, 5, 47, '2026-04-09 23:55:37', NULL),
(1097, 'Batik tulis madura halus', 0.804167, 4, 48, '2026-04-14 03:56:21', NULL),
(1098, 'Motif burung bangau biru', 0.725, 4, 48, '2026-04-10 00:06:37', NULL),
(1099, 'Kain gentongan motif jagad', 0.805556, 3, 49, '2026-04-10 01:34:31', NULL),
(1100, 'Batik untuk acara pernikahan', 0.705159, 6, 46, '2026-04-10 01:39:54', NULL),
(1101, 'Motif bunga melati cokelat', 0.7, 3, 49, '2026-04-10 01:56:32', NULL),
(1102, 'Kain batik katun santung', 0.817857, 6, 46, '2026-04-10 02:21:13', NULL),
(1103, 'Batik untuk hantaran pernikahan', 0.833333, 2, 50, '2026-04-14 05:01:19', NULL),
(1104, 'Batik tulis warna oranye motif bunga', 0.805556, 3, 49, '2026-04-10 03:12:53', NULL),
(1105, 'Kain panjang primis halus', 0.521032, 5, 47, '2026-04-10 03:13:40', NULL),
(1106, 'Batik Gentongan motif tumpal', 0.804167, 4, 48, '2026-04-10 03:14:14', NULL),
(1109, 'Motif kembang tanjung', 0.515179, 4, 48, '2026-04-10 03:09:54', NULL),
(1113, 'Motif kembang tanjung warna cokelat', 0.8, 6, 46, '2026-04-10 03:15:23', NULL),
(1114, 'Batik murah untuk seragam kantor', 0.739286, 5, 47, '2026-04-10 03:16:35', NULL),
(1115, 'Batik sutra warna emas eksklusif', 0.805556, 3, 49, '2026-04-10 22:27:18', NULL),
(1116, 'Motif burung bangau warna hijau', 0.729167, 4, 48, '2026-04-10 22:29:21', NULL),
(1117, 'Batik tulis Madura bahan sutra', 0.757937, 6, 46, '2026-04-10 22:32:46', NULL),
(1118, 'Kain batik sarung motif klasik', 0.804167, 4, 48, '2026-04-10 22:34:08', NULL),
(1119, 'Batik pesisiran motif biota laut', 0.698413, 3, 49, '2026-04-10 22:35:39', NULL),
(1120, 'Batik tulis halus motif parang sogan', 0.804167, 4, 48, '2026-04-10 22:43:19', NULL),
(1121, 'Kain katun motif daun merah', 0.563492, 5, 47, '2026-04-10 22:46:31', NULL),
(1122, 'Batik Tanjung Bumi warna hitam putih', 0.804167, 4, 48, '2026-04-10 22:48:08', NULL),
(1123, 'Motif sisik naga emas', 0.82602, 7, 45, '2026-04-10 22:49:31', NULL),
(1124, 'Batik untuk hantaran lamaran', 0.757937, 6, 46, '2026-04-10 22:51:12', NULL),
(1125, 'Batik Gentongan asli Madura', 0.81, 5, 47, '2026-04-14 06:57:18', NULL),
(1126, 'Motif kembang setaman warna warni', 0.873413, 6, 46, '2026-04-10 23:00:09', NULL),
(1127, 'Kain batik tulis warna ungu', 0.817857, 6, 46, '2026-04-10 23:01:27', NULL),
(1128, 'Batik tulis Madura motif flora', 0.82602, 7, 45, '2026-04-10 23:02:43', NULL),
(1129, 'Batik bahan katun untuk pria', 0.796191, 5, 47, '2026-04-10 23:04:18', NULL),
(1130, 'Motif abstrak warna cerah', 0.729524, 5, 47, '2026-04-10 23:08:36', NULL),
(1131, 'Batik tulis eksklusif warna maroon', 0.739286, 5, 47, '2026-04-10 23:10:01', NULL),
(1132, 'Kain gentongan motif serabut kayu', 0.816667, 4, 48, '2026-04-10 23:11:22', NULL),
(1133, 'Batik tulis halus warna indigo', 0.835714, 6, 46, '2026-04-10 23:12:40', NULL),
(1134, 'Motif kembang tanjung klasik', 0.916667, 3, 49, '2026-04-10 23:13:43', NULL),
(1135, 'Batik tulis motif jagad Merah', 0.645833, 4, 48, '2026-04-10 23:21:09', NULL),
(1136, 'Kain batik warna kuning kunyit', 0.64881, 4, 48, '2026-04-10 23:23:06', NULL),
(1137, 'Batik Tanjung Bumi motif tumbuhan', 0.791667, 3, 49, '2026-04-10 23:24:35', NULL),
(1138, 'Motif burung hong merah', 0.791667, 3, 49, '2026-04-10 23:26:02', NULL),
(1139, 'Batik tulis untuk acara formal', 0.916667, 3, 49, '2026-04-10 23:26:57', NULL),
(1140, 'Kain sarung batik tulis Madura', 0.722619, 5, 47, '2026-04-10 23:31:55', NULL),
(1141, 'Motif bunga kecil warna biru', 0.780159, 6, 46, '2026-04-10 23:34:00', NULL),
(1142, 'Batik gentongan tahan lama', 0.805556, 3, 49, '2026-04-10 23:34:46', NULL),
(1143, 'Batik tulis halus motif kawung', 0.804167, 4, 48, '2026-04-10 23:35:45', NULL),
(1144, 'Kain panjang untuk pengantin', 0.804167, 4, 48, '2026-04-10 23:36:35', NULL),
(1145, 'Batik tulis warna alam sogan', 0.770833, 4, 48, '2026-04-10 23:41:10', NULL),
(1146, 'Motif sisik naga warna hijau', 0.805556, 3, 49, '2026-04-10 23:42:52', NULL),
(1147, 'Batik pesisiran motif ikan', 0.916667, 3, 49, '2026-04-10 23:44:03', NULL),
(1148, 'Kain batik bahan primisima', 0.804167, 4, 48, '2026-04-10 23:44:58', NULL),
(1149, 'Batik murah motif sederhana', 0.533333, 3, 49, '2026-04-10 23:46:04', NULL),
(1150, 'Batik tulis halus Madura klasik', 0.805556, 3, 49, '2026-04-10 23:50:40', NULL),
(1151, 'Motif kembang warna pink cerah', 0.81, 5, 47, '2026-04-10 23:51:47', NULL),
(1152, 'Kain batik tulis warna toska', 0.804167, 4, 48, '2026-04-10 23:52:42', NULL),
(1153, 'Batik Gentongan warna gelap', 0.569577, 6, 46, '2026-04-10 23:54:21', NULL),
(1154, 'Motif biota laut warna warni', 0.617857, 4, 48, '2026-04-10 23:55:47', NULL),
(1155, 'Batik tulis untuk pesta pernikahan', 0.729167, 4, 48, '2026-04-10 23:56:48', NULL),
(1156, 'Motif burung merak biru', 0.916667, 3, 49, '2026-04-10 23:57:46', NULL),
(1157, 'Kain batik sutra asli Tanjung Bumi', 0.854167, 4, 48, '2026-04-10 23:58:56', NULL),
(1158, 'Batik motif daun simetris', 0.81, 5, 47, '2026-04-10 23:59:55', NULL),
(1159, 'Batik warna hitam motif emas', 0.805556, 3, 49, '2026-04-11 00:01:07', NULL),
(1160, 'Motif bunga kembang kertas', 0.916667, 3, 49, '2026-04-11 01:26:10', NULL),
(1161, 'Batik tulis halus warna krem', 0.804167, 4, 48, '2026-04-11 01:27:21', NULL),
(1162, 'Kain gentongan motif tradisional', 0.82602, 7, 45, '2026-04-11 01:28:21', NULL),
(1163, 'Batik tulis Madura murah', 0.625132, 6, 46, '2026-04-11 01:29:50', NULL),
(1164, 'Motif naga warna cokelat tua', 0.805556, 3, 49, '2026-04-11 01:31:19', NULL),
(1165, 'Batik tulis motif mega mendung madura', 0.805556, 3, 49, '2026-04-11 01:39:06', NULL),
(1166, 'Kain katun halus warna merah', 0.672619, 5, 47, '2026-04-11 01:40:23', NULL),
(1167, 'Batik Tanjung Bumi motif kembang', 0.817857, 6, 46, '2026-04-11 01:41:42', NULL),
(1168, 'Batik tulis eksklusif warna perak', 0.916667, 3, 49, '2026-04-11 01:42:48', NULL),
(1169, 'Kain panjang motif tumpal klasik', 0.711395, 7, 45, '2026-04-11 01:44:22', NULL),
(1170, 'Batik Gentongan warna biru laut', 0.916667, 3, 49, '2026-04-11 01:49:21', NULL),
(1171, 'Motif serat kayu warna alam', 0.916667, 3, 49, '2026-04-11 01:50:15', NULL),
(1172, 'Batik tulis halus motif bunga', 0.916667, 3, 49, '2026-04-11 01:52:04', NULL),
(1173, 'Kain batik tulis warna pastel', 0.639286, 5, 47, '2026-04-11 01:53:25', NULL),
(1174, 'Batik untuk seragam guru', 0.680556, 3, 49, '2026-04-11 01:54:20', NULL),
(1175, 'Batik madura motif abstrak unik', 0.757937, 6, 46, '2026-04-11 02:17:20', NULL),
(1176, 'Motif burung bangau warna hitam', 0.804167, 4, 48, '2026-04-11 02:18:06', NULL),
(1177, 'Kain batik tulis sutra halus', 0.805556, 3, 49, '2026-04-11 02:18:48', NULL),
(1178, 'Batik Tanjung Bumi motif flora biru', 0.833333, 3, 49, '2026-04-11 02:19:47', NULL),
(1179, 'Batik tulis murah warna cerah', 0.817857, 6, 46, '2026-04-11 02:20:30', NULL),
(1180, 'Motif parang warna cokelat sogan', 0.81, 5, 47, '2026-04-11 06:08:44', NULL),
(1181, 'Batik tulis halus motif pesisiran', 0.680688, 6, 46, '2026-04-11 06:12:55', NULL),
(1182, 'Kain gentongan motif burung emprit', 1, 2, 50, '2026-04-11 06:18:35', NULL),
(1183, 'Batik tulis Madura warna indigo asli', 0.56875, 4, 48, '2026-04-11 06:20:07', NULL),
(1184, 'Batik untuk kado spesial', 0.633333, 3, 49, '2026-04-11 06:21:08', NULL),
(1185, 'Batik tulis motif sisik naga hitam', 0.597222, 5, 47, '2026-04-11 06:36:49', NULL),
(1186, 'Kain batik warna terakota', 0.805556, 3, 49, '2026-04-11 06:41:18', NULL),
(1187, 'Batik Tanjung Bumi bahan primis', 0.804167, 4, 48, '2026-04-11 06:42:17', NULL),
(1188, 'Motif kembang tanjung warna ungu', 0.95, 4, 48, '2026-04-11 06:43:27', NULL),
(1189, 'Batik tulis halus untuk wisuda', 0.916667, 3, 49, '2026-04-11 06:44:15', NULL),
(1190, 'Kain batik tulis motif fauna', 0.805556, 3, 49, '2026-04-11 07:10:19', NULL),
(1191, 'Batik Gentongan warna cokelat tua', 0.729167, 4, 48, '2026-04-11 07:11:46', NULL),
(1192, 'Motif bunga matahari kuning', 0.759524, 5, 47, '2026-04-11 07:12:54', NULL),
(1193, 'Batik tulis madura motif kontemporer', 0.817857, 6, 46, '2026-04-11 07:14:09', NULL),
(1194, 'Batik warna warni untuk anak muda', 0.82602, 7, 45, '2026-04-11 07:15:05', NULL),
(1195, 'Batik tulis halus motif tumbuhan laut', 0.804167, 4, 48, '2026-04-11 07:21:15', NULL),
(1196, 'Kain panjang batik tulis warna hijau', 0.866667, 3, 49, '2026-04-11 07:22:55', NULL),
(1197, 'Batik Tanjung Bumi motif klasik Madura', 0.817857, 6, 46, '2026-04-11 07:23:59', NULL),
(1198, 'Motif kembang setaman pink', 0.804167, 4, 48, '2026-04-11 07:25:23', NULL),
(1199, 'Batik tulis murah bahan santung', 0.722619, 5, 47, '2026-04-11 07:26:17', NULL),
(1200, 'Batik Gentongan motif tumpal merah', 0.8, 6, 46, '2026-04-11 07:46:08', NULL),
(1201, 'Motif serat kayu warna cokelat', 0.805556, 3, 49, '2026-04-11 07:46:57', NULL),
(1202, 'Batik tulis halus warna biru tua', 0.916667, 3, 49, '2026-04-11 07:47:48', NULL),
(1203, 'Kain batik tulis madura motif burung', 0.8875, 4, 48, '2026-04-11 07:48:37', NULL),
(1204, 'Batik untuk hantaran pengantin', 0.82602, 7, 45, '2026-04-11 07:49:34', NULL),
(1205, 'Motif abstrak warna gelap', 0.8875, 4, 48, '2026-04-11 23:44:08', NULL),
(1206, 'Batik tulis warna merah maroon', 0.722619, 5, 47, '2026-04-11 23:45:12', NULL),
(1207, 'Kain batik katun primisima halus', 0.757937, 6, 46, '2026-04-11 23:46:14', NULL),
(1208, 'Batik Tanjung Bumi motif tradisional', 0.637585, 7, 45, '2026-04-11 23:47:14', NULL),
(1209, 'Batik tulis untuk kerja kantor', 0.732143, 4, 48, '2026-04-11 23:48:03', NULL),
(1210, 'Batik tulis motif naga api', 0.805556, 3, 49, '2026-04-12 00:14:12', NULL),
(1211, 'Kain batik warna putih tulang', 0.804167, 4, 48, '2026-04-12 00:14:51', NULL),
(1214, 'Batik Gentongan motif bunga tanjung', 0.892857, 4, 48, '2026-04-12 00:16:04', NULL),
(1215, 'Batik madura tulis warna alam', 0.81, 5, 47, '2026-04-12 00:16:59', NULL),
(1216, 'Motif kembang warna jingga', 0.81, 5, 47, '2026-04-12 00:18:01', NULL),
(1217, 'Batik tulis halus motif kawung madura', 0.732143, 4, 48, '2026-04-12 00:52:36', NULL),
(1218, 'Kain sarung batik tulis warna hitam', 0.804167, 4, 48, '2026-04-12 00:55:02', NULL),
(1219, 'Batik Tanjung Bumi motif biota laut', 0.817857, 6, 46, '2026-04-12 00:56:42', NULL),
(1220, 'Batik tulis eksklusif harga tinggi', 0.81, 5, 47, '2026-04-12 00:58:15', NULL),
(1221, 'Motif burung hong hijau', 0.916667, 3, 49, '2026-04-12 00:59:05', NULL),
(1222, 'Batik Gentongan warna warni cerah', 0.805556, 3, 49, '2026-04-12 01:29:09', NULL),
(1223, 'Motif bunga mawar merah', 0.8125, 4, 48, '2026-04-12 01:30:12', NULL),
(1224, 'Batik tulis halus bahan sutra alam', 0.722619, 5, 47, '2026-04-12 01:31:34', NULL),
(1225, 'Kain batik tulis madura warna cokelat', 0.82602, 7, 45, '2026-04-12 01:32:31', NULL),
(1226, 'Batik untuk acara adat', 0.805556, 3, 49, '2026-04-12 01:33:22', NULL),
(1227, 'Motif sisik naga warna biru emas', 0.757937, 6, 46, '2026-04-12 01:54:13', NULL),
(1228, 'Batik tulis halus motif simetris', 0.805556, 3, 49, '2026-04-12 01:55:14', NULL),
(1229, 'Kain batik tulis warna abu-abu', 0.722619, 5, 47, '2026-04-12 01:56:07', NULL),
(1230, 'Batik Tanjung Bumi motif klasik harian', 0.804167, 4, 48, '2026-04-12 01:57:19', NULL),
(1231, 'Batik murah motif burung', 0.916667, 3, 49, '2026-04-12 01:58:14', NULL),
(1232, 'Batik tulis madura warna pastel muda', 0.804167, 4, 48, '2026-04-12 02:08:36', NULL),
(1233, 'Motif kembang setaman warna biru', 0.81, 5, 47, '2026-04-12 02:09:29', NULL),
(1234, 'Kain gentongan motif serabut kayu asli', 0.81, 5, 47, '2026-04-12 02:13:44', NULL),
(1235, 'Batik tulis halus motif flora fauna', 0.82602, 7, 45, '2026-04-12 02:15:10', NULL),
(1236, 'Batik untuk seragam keluarga', 0.75, 2, 50, '2026-04-12 02:16:31', NULL),
(1237, 'Batik tulis motif parang rusak madura', 0.81, 5, 47, '2026-04-12 02:21:56', NULL),
(1239, 'Kain batik warna ungu tua', 0.805556, 3, 49, '2026-04-12 02:22:38', NULL),
(1240, 'Batik Tanjung Bumi motif burung merak', 0.804167, 4, 48, '2026-04-12 02:23:16', NULL),
(1241, 'Batik tulis halus bahan katun halus', 0.625, 2, 50, '2026-04-12 02:24:05', NULL),
(1242, 'Motif bunga warna cokelat muda', 0.553571, 3, 49, '2026-04-12 02:25:31', NULL),
(1244, 'Batik Gentongan motif abstrak biru', 0.804167, 4, 48, '2026-04-12 02:33:54', NULL),
(1245, 'Motif daun warna hijau botol', 0.757937, 6, 46, '2026-04-12 02:34:58', NULL),
(1246, 'Batik tulis madura warna sogan asli', 0.804167, 4, 48, '2026-04-12 02:36:16', NULL),
(1247, 'Kain batik tulis motif pesisiran unik', 0.805556, 3, 49, '2026-04-12 02:37:03', NULL),
(1248, 'Batik untuk oleh-oleh khas bangkalan', 0.729167, 4, 48, '2026-04-12 02:37:47', NULL),
(1249, 'Batik tulis halus motif kembang tanjung', 1, 4, 48, '2026-04-12 02:46:46', NULL),
(1251, 'Kain panjang batik tulis warna merah', 0.805556, 3, 49, '2026-04-12 02:47:16', NULL),
(1252, 'Batik Tanjung Bumi motif jagad raya', 0.81, 5, 47, '2026-04-12 02:48:18', NULL),
(1253, 'Batik tulis murah kualitas bagus', 0.729167, 4, 48, '2026-04-12 02:49:09', NULL),
(1254, 'Motif naga warna hitam putih', 0.625, 2, 50, '2026-04-12 02:49:50', NULL),
(1255, 'Batik Gentongan warna maroon klasik', 0.805556, 3, 49, '2026-04-12 06:26:03', NULL),
(1256, 'Motif burung bangau biru muda', 0.916667, 3, 49, '2026-04-12 06:27:03', NULL),
(1257, 'Batik tulis madura bahan primis', 0.619286, 5, 47, '2026-04-12 06:28:07', NULL),
(1258, 'Kain batik tulis warna kuning cerah', 0.757937, 6, 46, '2026-04-12 06:29:09', NULL),
(1259, 'Batik untuk baju pesta', 0.553571, 3, 49, '2026-04-12 06:29:57', NULL),
(1260, 'Batik tulis halus motif sisik ikan', 1, 2, 50, '2026-04-12 06:44:05', NULL),
(1261, 'Motif kembang warna merah muda', 0.645833, 4, 48, '2026-04-12 06:46:07', NULL),
(1263, 'Batik Tanjung Bumi warna indigo gelap', 0.804167, 4, 48, '2026-04-12 06:51:14', NULL),
(1264, 'Kain batik tulis sutra motif klasik', 0.805556, 3, 49, '2026-04-12 06:52:01', NULL),
(1265, 'Batik murah untuk jarik', 0.519286, 5, 47, '2026-04-12 06:53:45', NULL),
(1266, 'Batik tulis madura motif flora fauna', 0.804167, 4, 48, '2026-04-12 07:11:15', NULL),
(1267, 'Kain batik warna oranye terang', 0.916667, 3, 49, '2026-04-12 07:14:40', NULL),
(1268, 'Batik Gentongan motif tumpal biru', 0.619286, 5, 47, '2026-04-12 07:20:14', NULL),
(1269, 'Batik tulis halus warna krem cokelat', 0.619286, 5, 47, '2026-04-12 07:24:42', NULL),
(1270, 'Motif bunga matahari merah', 0.587302, 3, 49, '2026-04-12 07:32:40', NULL),
(1271, 'Batik tulis motif burung hong emas', 1, 2, 50, '2026-04-12 07:43:56', NULL),
(1272, 'Kain panjang batik warna hitam pekat', 0.805556, 3, 49, '2026-04-12 07:45:11', NULL),
(1273, 'Batik Tanjung Bumi motif serat kayu', 0.81, 5, 47, '2026-04-12 07:46:13', NULL),
(1274, 'Batik tulis halus madura warna alam', 0.817857, 6, 46, '2026-04-12 07:47:15', NULL),
(1275, 'Batik untuk seragam batik kantor', 0.817857, 6, 46, '2026-04-12 07:48:11', NULL),
(1276, 'Batik Gentongan warna hijau lumut', 0.792857, 4, 48, '2026-04-12 23:30:20', NULL),
(1277, 'Motif kembang tanjung warna perak', 0.817857, 6, 46, '2026-04-12 23:31:35', NULL),
(1278, 'Batik tulis halus motif pesisir cerah', 0.722619, 5, 47, '2026-04-12 23:32:38', NULL),
(1279, 'Kain batik tulis bahan katun santung', 0.757937, 6, 46, '2026-04-12 23:33:44', NULL),
(1280, 'Batik murah warna gelap', 0.722619, 5, 47, '2026-04-12 23:35:23', NULL),
(1281, 'Batik tulis madura motif parang biru', 0.82602, 7, 45, '2026-04-12 23:40:44', NULL),
(1282, 'Motif naga warna merah menyala', 0.817857, 6, 46, '2026-04-12 23:41:53', NULL),
(1283, 'Batik Tanjung Bumi warna cokelat tua', 0.722619, 5, 47, '2026-04-12 23:43:15', NULL),
(1284, 'Kain batik tulis sutra motif bunga', 0.757937, 6, 46, '2026-04-12 23:44:11', NULL),
(1285, 'Batik untuk kado ulang tahun', 0.757937, 6, 46, '2026-04-12 23:45:11', NULL),
(1286, 'Batik Gentongan asli Bangkalan Madura', 0.81, 5, 47, '2026-04-12 23:59:20', NULL),
(1287, 'Motif biota laut warna hijau toska', 0.82602, 7, 45, '2026-04-13 00:00:34', NULL),
(1288, 'Batik tulis halus warna ungu muda', 0.757937, 6, 46, '2026-04-13 00:01:56', NULL),
(1289, 'Kain batik tulis madura motif jagad', 0.82602, 7, 45, '2026-04-13 00:02:59', NULL),
(1290, 'Batik untuk acara lamaran', 0.82602, 7, 45, '2026-04-13 00:04:12', NULL),
(1291, 'Batik tulis motif bunga mawar biru', 0.705159, 6, 46, '2026-04-13 00:10:47', NULL),
(1292, 'Kain batik warna kuning emas klasik', 0.82602, 7, 45, '2026-04-13 00:11:48', NULL),
(1293, 'Batik Tanjung Bumi motif sisik naga', 1, 1, 51, '2026-04-13 00:13:14', NULL),
(1294, 'Batik tulis halus madura bahan sutra', 0.82602, 7, 45, '2026-04-13 00:14:12', NULL),
(1295, 'Motif burung merak warna warni', 0.873639, 7, 45, '2026-04-13 00:15:52', NULL),
(1296, 'Batik Gentongan warna biru indigo asli', 0.82602, 7, 45, '2026-04-13 00:22:51', NULL),
(1297, 'Motif serat kayu warna merah bata', 0.82602, 7, 45, '2026-04-13 00:24:01', NULL),
(1298, 'Batik tulis halus warna hitam emas', 0.822768, 8, 44, '2026-04-13 00:25:12', NULL),
(1299, 'Kain batik tulis madura murah harian', 0.82602, 7, 45, '2026-04-13 00:26:03', NULL),
(1300, 'Batik untuk hantaran nikah', 0.841226, 9, 43, '2026-04-13 00:27:05', NULL),
(1301, 'Batik tulis motif kembang setaman merah', 0.82602, 7, 45, '2026-04-13 00:46:45', NULL),
(1302, 'Kain panjang batik warna sogan halus', 0.82602, 7, 45, '2026-04-13 00:47:57', NULL),
(1303, 'Batik Tanjung Bumi motif flora unik', 0.841226, 9, 43, '2026-04-13 00:49:02', NULL),
(1304, 'Batik tulis madura warna pastel cerah', 0.841226, 9, 43, '2026-04-13 00:50:17', NULL),
(1305, 'Motif abstrak warna biru muda', 0.82602, 7, 45, '2026-04-13 00:52:05', NULL),
(1306, 'Batik Gentongan motif burung emprit hijau', 0.777778, 3, 49, '2026-04-13 00:59:19', NULL),
(1307, 'Motif bunga warna cokelat kehitaman', 0.82602, 7, 45, '2026-04-13 01:00:31', NULL),
(1308, 'Batik tulis halus madura warna warni', 0.728704, 6, 46, '2026-04-13 01:01:36', NULL),
(1309, 'Kain batik tulis bahan katun primis', 0.833879, 8, 44, '2026-04-13 01:03:17', NULL),
(1310, 'Batik untuk baju formal pria', 0.841226, 9, 43, '2026-04-13 01:04:27', NULL),
(1311, 'Batik tulis motif jagad madura biru', 0.82602, 7, 45, '2026-04-13 01:12:35', NULL),
(1312, 'Kain batik warna maroon motif emas', 0.841226, 9, 43, '2026-04-13 01:13:56', NULL),
(1313, 'Batik Tanjung Bumi motif kembang tanjungBatik Tanjung Bumi motif kembang tanjung', 1, 4, 48, '2026-04-13 01:15:03', NULL),
(1314, 'Batik tulis halus eksklusif sutra', 0.805556, 3, 49, '2026-04-13 01:17:25', NULL),
(1315, 'Batik murah bahan kain santung', 0.82602, 7, 45, '2026-04-13 01:18:21', NULL);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin`
--
ALTER TABLE `admin`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `batik`
--
ALTER TABLE `batik`
  ADD PRIMARY KEY (`id`),
  ADD KEY `admin_id` (`admin_id`);

--
-- Indexes for table `evaluations`
--
ALTER TABLE `evaluations`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_query` (`query`),
  ADD KEY `batik_id` (`batik_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `admin`
--
ALTER TABLE `admin`
  MODIFY `id` int(10) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=42;

--
-- AUTO_INCREMENT for table `batik`
--
ALTER TABLE `batik`
  MODIFY `id` int(10) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=133;

--
-- AUTO_INCREMENT for table `evaluations`
--
ALTER TABLE `evaluations`
  MODIFY `id` int(10) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=1369;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `batik`
--
ALTER TABLE `batik`
  ADD CONSTRAINT `batik_ibfk_1` FOREIGN KEY (`admin_id`) REFERENCES `admin` (`id`);

--
-- Constraints for table `evaluations`
--
ALTER TABLE `evaluations`
  ADD CONSTRAINT `evaluations_ibfk_1` FOREIGN KEY (`batik_id`) REFERENCES `batik` (`id`),
  ADD CONSTRAINT `evaluations_ibfk_2` FOREIGN KEY (`batik_id`) REFERENCES `batik` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
