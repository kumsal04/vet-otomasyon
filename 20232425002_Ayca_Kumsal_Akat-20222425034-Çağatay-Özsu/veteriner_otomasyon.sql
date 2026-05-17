-- phpMyAdmin SQL Dump
-- version 5.1.2
-- https://www.phpmyadmin.net/
--
-- Anamakine: localhost:8889
-- Üretim Zamanı: 21 Ara 2025, 14:07:40
-- Sunucu sürümü: 5.7.24
-- PHP Sürümü: 8.3.1

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Veritabanı: `veteriner_otomasyon`
--
CREATE DATABASE IF NOT EXISTS `veteriner_otomasyon` DEFAULT CHARACTER SET utf8 COLLATE utf8_general_ci;
USE `veteriner_otomasyon`;

-- --------------------------------------------------------

--
-- Tablo için tablo yapısı `hayvanlar`
--

DROP TABLE IF EXISTS `hayvanlar`;
CREATE TABLE `hayvanlar` (
  `id` int(11) NOT NULL,
  `kullanici_id` int(11) DEFAULT NULL,
  `hayvan_adi` varchar(50) NOT NULL,
  `tur_cins` varchar(100) DEFAULT NULL,
  `gecmis_hastaliklar` text,
  `asi_takvimi` text,
  `veteriner_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

--
-- Tablo döküm verisi `hayvanlar`
--

INSERT INTO `hayvanlar` (`id`, `kullanici_id`, `hayvan_adi`, `tur_cins`, `gecmis_hastaliklar`, `asi_takvimi`, `veteriner_id`) VALUES
(1, 3, 'Simba', 'Terrier', 'yok', NULL, 2),
(2, 4, 'Bal', 'poodle', 'grip', NULL, 1),
(3, 5, 'cookie', 'poodle', 'kanlı ishal', NULL, 2);

-- --------------------------------------------------------

--
-- Tablo için tablo yapısı `kullanicilar`
--

DROP TABLE IF EXISTS `kullanicilar`;
CREATE TABLE `kullanicilar` (
  `id` int(11) NOT NULL,
  `kullanici_adi` varchar(50) NOT NULL,
  `sifre` varchar(50) NOT NULL,
  `rol` enum('admin','kullanici') DEFAULT 'kullanici'
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

--
-- Tablo döküm verisi `kullanicilar`
--

INSERT INTO `kullanicilar` (`id`, `kullanici_adi`, `sifre`, `rol`) VALUES
(1, 'AhmetYilmaz', '12345', 'admin'),
(2, 'ElifKaya', '12345', 'admin'),
(3, 'ayca', '6457', 'kullanici'),
(4, 'çağatay', '1234', 'kullanici'),
(5, 'talya', '0000', 'kullanici'),
(6, 'Mehmet Gül', '12345', 'admin');

-- --------------------------------------------------------

--
-- Tablo için tablo yapısı `randevular`
--

DROP TABLE IF EXISTS `randevular`;
CREATE TABLE `randevular` (
  `id` int(11) NOT NULL,
  `hayvan_id` int(11) DEFAULT NULL,
  `tarih_saat` varchar(50) DEFAULT NULL,
  `durum` varchar(30) DEFAULT 'Onay Bekliyor'
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

--
-- Tablo döküm verisi `randevular`
--

INSERT INTO `randevular` (`id`, `hayvan_id`, `tarih_saat`, `durum`) VALUES
(1, 1, '25.12.2025 13.00', 'Reddedildi'),
(2, 3, '1.01.2026', 'Onaylandı');

-- --------------------------------------------------------

--
-- Tablo için tablo yapısı `veterinerler`
--

DROP TABLE IF EXISTS `veterinerler`;
CREATE TABLE `veterinerler` (
  `id` int(11) NOT NULL,
  `ad_soyad` varchar(100) NOT NULL,
  `uzmanlik` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8;

--
-- Tablo döküm verisi `veterinerler`
--

INSERT INTO `veterinerler` (`id`, `ad_soyad`, `uzmanlik`) VALUES
(1, 'AhmetYilmaz', 'Cerrahi'),
(2, 'ElifKaya', 'Dahiliye'),
(3, 'Mehmet Gül', 'Doğum');

--
-- Dökümü yapılmış tablolar için indeksler
--

--
-- Tablo için indeksler `hayvanlar`
--
ALTER TABLE `hayvanlar`
  ADD PRIMARY KEY (`id`),
  ADD KEY `kullanici_id` (`kullanici_id`),
  ADD KEY `veteriner_id` (`veteriner_id`);

--
-- Tablo için indeksler `kullanicilar`
--
ALTER TABLE `kullanicilar`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `kullanici_adi` (`kullanici_adi`);

--
-- Tablo için indeksler `randevular`
--
ALTER TABLE `randevular`
  ADD PRIMARY KEY (`id`),
  ADD KEY `hayvan_id` (`hayvan_id`);

--
-- Tablo için indeksler `veterinerler`
--
ALTER TABLE `veterinerler`
  ADD PRIMARY KEY (`id`);

--
-- Dökümü yapılmış tablolar için AUTO_INCREMENT değeri
--

--
-- Tablo için AUTO_INCREMENT değeri `hayvanlar`
--
ALTER TABLE `hayvanlar`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Tablo için AUTO_INCREMENT değeri `kullanicilar`
--
ALTER TABLE `kullanicilar`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- Tablo için AUTO_INCREMENT değeri `randevular`
--
ALTER TABLE `randevular`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- Tablo için AUTO_INCREMENT değeri `veterinerler`
--
ALTER TABLE `veterinerler`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Dökümü yapılmış tablolar için kısıtlamalar
--

--
-- Tablo kısıtlamaları `hayvanlar`
--
ALTER TABLE `hayvanlar`
  ADD CONSTRAINT `hayvanlar_ibfk_1` FOREIGN KEY (`kullanici_id`) REFERENCES `kullanicilar` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `hayvanlar_ibfk_2` FOREIGN KEY (`veteriner_id`) REFERENCES `veterinerler` (`id`);

--
-- Tablo kısıtlamaları `randevular`
--
ALTER TABLE `randevular`
  ADD CONSTRAINT `randevular_ibfk_1` FOREIGN KEY (`hayvan_id`) REFERENCES `hayvanlar` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
