-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Hôte : localhost
-- Généré le : mar. 13 oct. 2026 à 22:01
-- Version du serveur : 10.4.28-MariaDB
-- Version de PHP : 8.0.28

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données : `numo_db`
--

-- --------------------------------------------------------

--
-- Structure de la table `Activities`
--

CREATE TABLE `Activities` (
  `activity_id` int(11) NOT NULL,
  `creche_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `educator_id` int(11) DEFAULT NULL,
  `activity_date` date NOT NULL,
  `title` varchar(150) NOT NULL,
  `description` text DEFAULT NULL,
  `activity_type` varchar(100) DEFAULT NULL,
  `notes` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Activities`
--

INSERT INTO `Activities` (`activity_id`, `creche_id`, `child_id`, `educator_id`, `activity_date`, `title`, `description`, `activity_type`, `notes`) VALUES
(1, 1, 1, 2, '2026-10-13', 'Color recognition', 'Recognizing basic colors', 'Educational', NULL);

-- --------------------------------------------------------

--
-- Structure de la table `Announcements`
--

CREATE TABLE `Announcements` (
  `announcement_id` int(11) NOT NULL,
  `creche_id` int(11) NOT NULL,
  `admin_id` int(11) DEFAULT NULL,
  `title` varchar(200) NOT NULL,
  `content` text NOT NULL,
  `published_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `is_published` tinyint(1) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Announcements`
--

INSERT INTO `Announcements` (`announcement_id`, `creche_id`, `admin_id`, `title`, `content`, `published_at`, `is_published`) VALUES
(1, 1, 1, 'Welcome to Numo', 'Welcome to our nursery platform.', '2026-10-13 19:10:49', 1);

-- --------------------------------------------------------

--
-- Structure de la table `Attendance`
--

CREATE TABLE `Attendance` (
  `attendance_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `attendance_date` date NOT NULL,
  `status` enum('present','absent') NOT NULL,
  `arrival_time` time DEFAULT NULL,
  `departure_time` time DEFAULT NULL,
  `recorded_by` int(11) DEFAULT NULL,
  `notes` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Attendance`
--

INSERT INTO `Attendance` (`attendance_id`, `child_id`, `attendance_date`, `status`, `arrival_time`, `departure_time`, `recorded_by`, `notes`) VALUES
(1, 1, '2026-10-13', 'present', '08:17:00', NULL, 2, NULL);

-- --------------------------------------------------------

--
-- Structure de la table `AuthorizedPersons`
--

CREATE TABLE `AuthorizedPersons` (
  `authorized_person_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `full_name` varchar(100) NOT NULL,
  `relationship` varchar(50) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `is_authorized` tinyint(1) DEFAULT 1,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `ChildGuardians`
--

CREATE TABLE `ChildGuardians` (
  `child_id` int(11) NOT NULL,
  `parent_id` int(11) NOT NULL,
  `relationship` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `ChildGuardians`
--

INSERT INTO `ChildGuardians` (`child_id`, `parent_id`, `relationship`) VALUES
(1, 3, 'Parent');

-- --------------------------------------------------------

--
-- Structure de la table `Children`
--

CREATE TABLE `Children` (
  `child_id` int(11) NOT NULL,
  `creche_id` int(11) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `birth_date` date NOT NULL,
  `gender` enum('male','female','other') DEFAULT NULL,
  `medical_notes` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `group_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Children`
--

INSERT INTO `Children` (`child_id`, `creche_id`, `first_name`, `last_name`, `birth_date`, `gender`, `medical_notes`, `created_at`, `group_id`) VALUES
(1, 1, 'Lina', 'Test', '2022-05-15', 'female', NULL, '2026-10-13 19:10:48', NULL);

-- --------------------------------------------------------

--
-- Structure de la table `Creches`
--

CREATE TABLE `Creches` (
  `creche_id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL,
  `address` varchar(255) DEFAULT NULL,
  `phone` varchar(30) DEFAULT NULL,
  `email` varchar(150) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Creches`
--

INSERT INTO `Creches` (`creche_id`, `name`, `address`, `phone`, `email`, `created_at`) VALUES
(1, 'Numo Test Nursery', 'Boumerdes, Algeria', '0550000000', 'nursery@example.com', '2026-10-13 19:10:48');

-- --------------------------------------------------------

--
-- Structure de la table `DailyReports`
--

CREATE TABLE `DailyReports` (
  `report_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `educator_id` int(11) DEFAULT NULL,
  `report_date` date NOT NULL,
  `observation` text DEFAULT NULL,
  `mood` varchar(50) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `DailyReports`
--

INSERT INTO `DailyReports` (`report_id`, `child_id`, `educator_id`, `report_date`, `observation`, `mood`, `created_at`) VALUES
(1, 1, 2, '2026-10-13', 'Participated in the group activity.', 'Happy', '2026-10-13 19:10:49');

-- --------------------------------------------------------

--
-- Structure de la table `Groups`
--

CREATE TABLE `Groups` (
  `group_id` int(11) NOT NULL,
  `creche_id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `age_range` varchar(100) DEFAULT NULL,
  `educator_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `Meals`
--

CREATE TABLE `Meals` (
  `meal_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `recorded_by` int(11) DEFAULT NULL,
  `meal_date` date NOT NULL,
  `meal_type` enum('breakfast','lunch','snack','dinner') NOT NULL,
  `meal_time` time DEFAULT NULL,
  `description` text DEFAULT NULL,
  `amount_eaten` enum('all','most','some','none') DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Meals`
--

INSERT INTO `Meals` (`meal_id`, `child_id`, `recorded_by`, `meal_date`, `meal_type`, `meal_time`, `description`, `amount_eaten`) VALUES
(1, 1, 2, '2026-10-13', 'breakfast', '08:45:00', 'Milk and bread', 'most');

-- --------------------------------------------------------

--
-- Structure de la table `Media`
--

CREATE TABLE `Media` (
  `media_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `uploaded_by` int(11) DEFAULT NULL,
  `file_url` varchar(500) NOT NULL,
  `media_type` enum('photo','video') NOT NULL,
  `caption` varchar(255) DEFAULT NULL,
  `uploaded_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `Menus`
--

CREATE TABLE `Menus` (
  `menu_id` int(11) NOT NULL,
  `creche_id` int(11) NOT NULL,
  `menu_date` date NOT NULL,
  `meal_type` enum('breakfast','lunch','snack','dinner') NOT NULL,
  `description` text NOT NULL,
  `created_by` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Menus`
--

INSERT INTO `Menus` (`menu_id`, `creche_id`, `menu_date`, `meal_type`, `description`, `created_by`) VALUES
(1, 1, '2026-10-13', 'lunch', 'Vegetables and rice', 2);

-- --------------------------------------------------------

--
-- Structure de la table `Naps`
--

CREATE TABLE `Naps` (
  `nap_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `recorded_by` int(11) DEFAULT NULL,
  `nap_date` date NOT NULL,
  `start_time` time NOT NULL,
  `end_time` time DEFAULT NULL,
  `notes` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Naps`
--

INSERT INTO `Naps` (`nap_id`, `child_id`, `recorded_by`, `nap_date`, `start_time`, `end_time`, `notes`) VALUES
(1, 1, 2, '2026-10-13', '13:00:00', '14:30:00', NULL);

-- --------------------------------------------------------

--
-- Structure de la table `Payments`
--

CREATE TABLE `Payments` (
  `payment_id` int(11) NOT NULL,
  `child_id` int(11) NOT NULL,
  `amount_due` decimal(10,2) NOT NULL,
  `amount_paid` decimal(10,2) DEFAULT 0.00,
  `due_date` date DEFAULT NULL,
  `payment_status` enum('unpaid','partially_paid','paid') DEFAULT 'unpaid',
  `payment_method` varchar(50) DEFAULT NULL,
  `paid_at` datetime DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Payments`
--

INSERT INTO `Payments` (`payment_id`, `child_id`, `amount_due`, `amount_paid`, `due_date`, `payment_status`, `payment_method`, `paid_at`, `created_at`) VALUES
(1, 1, 5000.00, 0.00, '2026-10-13', 'unpaid', NULL, NULL, '2026-10-13 19:10:49');

-- --------------------------------------------------------

--
-- Structure de la table `PaymentTransactions`
--

CREATE TABLE `PaymentTransactions` (
  `transaction_id` int(11) NOT NULL,
  `payment_id` int(11) NOT NULL,
  `amount` decimal(10,2) NOT NULL,
  `payment_method` varchar(50) NOT NULL,
  `provider` varchar(100) DEFAULT NULL,
  `transaction_reference` varchar(255) DEFAULT NULL,
  `status` enum('pending','successful','failed','refunded') NOT NULL DEFAULT 'pending',
  `transaction_date` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `Users`
--

CREATE TABLE `Users` (
  `user_id` int(11) NOT NULL,
  `creche_id` int(11) DEFAULT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `email` varchar(150) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role` enum('admin','educator','parent') NOT NULL,
  `is_active` tinyint(1) DEFAULT 1,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `Users`
--

INSERT INTO `Users` (`user_id`, `creche_id`, `first_name`, `last_name`, `email`, `password_hash`, `role`, `is_active`, `created_at`) VALUES
(1, 1, 'Admin', 'Test', 'admin@example.com', 'TEST_HASH_NOT_FOR_LOGIN', 'admin', 1, '2026-10-13 19:10:48'),
(2, 1, 'Educator', 'Test', 'educator@example.com', 'TEST_HASH_NOT_FOR_LOGIN', 'educator', 1, '2026-10-13 19:10:48'),
(3, 1, 'Parent', 'Test', 'parent@example.com', 'TEST_HASH_NOT_FOR_LOGIN', 'parent', 1, '2026-10-13 19:10:48');

--
-- Index pour les tables déchargées
--

--
-- Index pour la table `Activities`
--
ALTER TABLE `Activities`
  ADD PRIMARY KEY (`activity_id`),
  ADD KEY `creche_id` (`creche_id`),
  ADD KEY `educator_id` (`educator_id`),
  ADD KEY `idx_activity_child_date` (`child_id`,`activity_date`);

--
-- Index pour la table `Announcements`
--
ALTER TABLE `Announcements`
  ADD PRIMARY KEY (`announcement_id`),
  ADD KEY `creche_id` (`creche_id`),
  ADD KEY `admin_id` (`admin_id`);

--
-- Index pour la table `Attendance`
--
ALTER TABLE `Attendance`
  ADD PRIMARY KEY (`attendance_id`),
  ADD UNIQUE KEY `child_id` (`child_id`,`attendance_date`),
  ADD KEY `recorded_by` (`recorded_by`);

--
-- Index pour la table `AuthorizedPersons`
--
ALTER TABLE `AuthorizedPersons`
  ADD PRIMARY KEY (`authorized_person_id`),
  ADD KEY `fk_authorized_person_child` (`child_id`);

--
-- Index pour la table `ChildGuardians`
--
ALTER TABLE `ChildGuardians`
  ADD PRIMARY KEY (`child_id`,`parent_id`),
  ADD KEY `parent_id` (`parent_id`);

--
-- Index pour la table `Children`
--
ALTER TABLE `Children`
  ADD PRIMARY KEY (`child_id`),
  ADD KEY `creche_id` (`creche_id`),
  ADD KEY `fk_children_group` (`group_id`);

--
-- Index pour la table `Creches`
--
ALTER TABLE `Creches`
  ADD PRIMARY KEY (`creche_id`);

--
-- Index pour la table `DailyReports`
--
ALTER TABLE `DailyReports`
  ADD PRIMARY KEY (`report_id`),
  ADD KEY `educator_id` (`educator_id`),
  ADD KEY `idx_report_child_date` (`child_id`,`report_date`);

--
-- Index pour la table `Groups`
--
ALTER TABLE `Groups`
  ADD PRIMARY KEY (`group_id`),
  ADD UNIQUE KEY `creche_id` (`creche_id`,`name`),
  ADD KEY `educator_id` (`educator_id`);

--
-- Index pour la table `Meals`
--
ALTER TABLE `Meals`
  ADD PRIMARY KEY (`meal_id`),
  ADD KEY `recorded_by` (`recorded_by`),
  ADD KEY `idx_meal_child_date` (`child_id`,`meal_date`);

--
-- Index pour la table `Media`
--
ALTER TABLE `Media`
  ADD PRIMARY KEY (`media_id`),
  ADD KEY `child_id` (`child_id`),
  ADD KEY `uploaded_by` (`uploaded_by`);

--
-- Index pour la table `Menus`
--
ALTER TABLE `Menus`
  ADD PRIMARY KEY (`menu_id`),
  ADD UNIQUE KEY `creche_id` (`creche_id`,`menu_date`,`meal_type`),
  ADD KEY `created_by` (`created_by`);

--
-- Index pour la table `Naps`
--
ALTER TABLE `Naps`
  ADD PRIMARY KEY (`nap_id`),
  ADD KEY `recorded_by` (`recorded_by`),
  ADD KEY `idx_nap_child_date` (`child_id`,`nap_date`);

--
-- Index pour la table `Payments`
--
ALTER TABLE `Payments`
  ADD PRIMARY KEY (`payment_id`),
  ADD KEY `idx_payment_child` (`child_id`);

--
-- Index pour la table `PaymentTransactions`
--
ALTER TABLE `PaymentTransactions`
  ADD PRIMARY KEY (`transaction_id`),
  ADD UNIQUE KEY `transaction_reference` (`transaction_reference`),
  ADD KEY `payment_id` (`payment_id`);

--
-- Index pour la table `Users`
--
ALTER TABLE `Users`
  ADD PRIMARY KEY (`user_id`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `creche_id` (`creche_id`);

--
-- AUTO_INCREMENT pour les tables déchargées
--

--
-- AUTO_INCREMENT pour la table `Activities`
--
ALTER TABLE `Activities`
  MODIFY `activity_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `Announcements`
--
ALTER TABLE `Announcements`
  MODIFY `announcement_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `Attendance`
--
ALTER TABLE `Attendance`
  MODIFY `attendance_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `AuthorizedPersons`
--
ALTER TABLE `AuthorizedPersons`
  MODIFY `authorized_person_id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `Children`
--
ALTER TABLE `Children`
  MODIFY `child_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `Creches`
--
ALTER TABLE `Creches`
  MODIFY `creche_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `DailyReports`
--
ALTER TABLE `DailyReports`
  MODIFY `report_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `Groups`
--
ALTER TABLE `Groups`
  MODIFY `group_id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `Meals`
--
ALTER TABLE `Meals`
  MODIFY `meal_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `Media`
--
ALTER TABLE `Media`
  MODIFY `media_id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `Menus`
--
ALTER TABLE `Menus`
  MODIFY `menu_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `Naps`
--
ALTER TABLE `Naps`
  MODIFY `nap_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `Payments`
--
ALTER TABLE `Payments`
  MODIFY `payment_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT pour la table `PaymentTransactions`
--
ALTER TABLE `PaymentTransactions`
  MODIFY `transaction_id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT pour la table `Users`
--
ALTER TABLE `Users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Contraintes pour les tables déchargées
--

--
-- Contraintes pour la table `Activities`
--
ALTER TABLE `Activities`
  ADD CONSTRAINT `activities_ibfk_1` FOREIGN KEY (`creche_id`) REFERENCES `Creches` (`creche_id`),
  ADD CONSTRAINT `activities_ibfk_2` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`),
  ADD CONSTRAINT `activities_ibfk_3` FOREIGN KEY (`educator_id`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Announcements`
--
ALTER TABLE `Announcements`
  ADD CONSTRAINT `announcements_ibfk_1` FOREIGN KEY (`creche_id`) REFERENCES `Creches` (`creche_id`),
  ADD CONSTRAINT `announcements_ibfk_2` FOREIGN KEY (`admin_id`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Attendance`
--
ALTER TABLE `Attendance`
  ADD CONSTRAINT `attendance_ibfk_1` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`),
  ADD CONSTRAINT `attendance_ibfk_2` FOREIGN KEY (`recorded_by`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `AuthorizedPersons`
--
ALTER TABLE `AuthorizedPersons`
  ADD CONSTRAINT `fk_authorized_person_child` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`) ON DELETE CASCADE;

--
-- Contraintes pour la table `ChildGuardians`
--
ALTER TABLE `ChildGuardians`
  ADD CONSTRAINT `childguardians_ibfk_1` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`) ON DELETE CASCADE,
  ADD CONSTRAINT `childguardians_ibfk_2` FOREIGN KEY (`parent_id`) REFERENCES `Users` (`user_id`) ON DELETE CASCADE;

--
-- Contraintes pour la table `Children`
--
ALTER TABLE `Children`
  ADD CONSTRAINT `children_ibfk_1` FOREIGN KEY (`creche_id`) REFERENCES `Creches` (`creche_id`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_children_group` FOREIGN KEY (`group_id`) REFERENCES `Groups` (`group_id`) ON DELETE SET NULL ON UPDATE CASCADE;

--
-- Contraintes pour la table `DailyReports`
--
ALTER TABLE `DailyReports`
  ADD CONSTRAINT `dailyreports_ibfk_1` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`),
  ADD CONSTRAINT `dailyreports_ibfk_2` FOREIGN KEY (`educator_id`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Groups`
--
ALTER TABLE `Groups`
  ADD CONSTRAINT `groups_ibfk_1` FOREIGN KEY (`creche_id`) REFERENCES `Creches` (`creche_id`) ON UPDATE CASCADE,
  ADD CONSTRAINT `groups_ibfk_2` FOREIGN KEY (`educator_id`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Meals`
--
ALTER TABLE `Meals`
  ADD CONSTRAINT `meals_ibfk_1` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`),
  ADD CONSTRAINT `meals_ibfk_2` FOREIGN KEY (`recorded_by`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Media`
--
ALTER TABLE `Media`
  ADD CONSTRAINT `media_ibfk_1` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`),
  ADD CONSTRAINT `media_ibfk_2` FOREIGN KEY (`uploaded_by`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Menus`
--
ALTER TABLE `Menus`
  ADD CONSTRAINT `menus_ibfk_1` FOREIGN KEY (`creche_id`) REFERENCES `Creches` (`creche_id`),
  ADD CONSTRAINT `menus_ibfk_2` FOREIGN KEY (`created_by`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Naps`
--
ALTER TABLE `Naps`
  ADD CONSTRAINT `naps_ibfk_1` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`),
  ADD CONSTRAINT `naps_ibfk_2` FOREIGN KEY (`recorded_by`) REFERENCES `Users` (`user_id`) ON DELETE SET NULL;

--
-- Contraintes pour la table `Payments`
--
ALTER TABLE `Payments`
  ADD CONSTRAINT `payments_ibfk_1` FOREIGN KEY (`child_id`) REFERENCES `Children` (`child_id`);

--
-- Contraintes pour la table `PaymentTransactions`
--
ALTER TABLE `PaymentTransactions`
  ADD CONSTRAINT `paymenttransactions_ibfk_1` FOREIGN KEY (`payment_id`) REFERENCES `Payments` (`payment_id`) ON UPDATE CASCADE;

--
-- Contraintes pour la table `Users`
--
ALTER TABLE `Users`
  ADD CONSTRAINT `users_ibfk_1` FOREIGN KEY (`creche_id`) REFERENCES `Creches` (`creche_id`) ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
