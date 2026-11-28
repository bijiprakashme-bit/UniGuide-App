-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 28, 2026 at 05:11 PM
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
-- Database: `uniguide_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `alembic_version`
--

CREATE TABLE `alembic_version` (
  `version_num` varchar(32) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `alembic_version`
--

INSERT INTO `alembic_version` (`version_num`) VALUES
('c98bd4fa0450');

-- --------------------------------------------------------

--
-- Table structure for table `audit_logs`
--

CREATE TABLE `audit_logs` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `action` varchar(100) NOT NULL,
  `resource_type` varchar(50) DEFAULT NULL,
  `resource_id` int(11) DEFAULT NULL,
  `ip_address` varchar(45) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `audit_logs`
--

INSERT INTO `audit_logs` (`id`, `user_id`, `action`, `resource_type`, `resource_id`, `ip_address`, `created_at`) VALUES
(1, 1, 'login', 'user', 1, '127.0.0.1', '2026-11-28 19:39:02'),
(2, NULL, 'login_failed', 'user', NULL, '127.0.0.1', '2026-11-28 19:41:32'),
(3, 4, 'register', 'user', 4, '127.0.0.1', '2026-11-28 19:42:15'),
(4, 4, 'logout', 'user', 4, '127.0.0.1', '2026-11-28 19:54:40'),
(5, 5, 'google_register', 'user', 5, '127.0.0.1', '2026-11-28 19:55:12'),
(6, 5, 'google_login', 'user', 5, '127.0.0.1', '2026-11-28 19:55:12'),
(7, 5, 'google_login', 'user', 5, '127.0.0.1', '2026-11-28 19:57:12'),
(8, 5, 'logout', 'user', 5, '127.0.0.1', '2026-11-28 20:00:13'),
(9, 5, 'google_login', 'user', 5, '127.0.0.1', '2026-11-28 20:00:22'),
(10, 1, 'login', 'user', 1, '127.0.0.1', '2026-11-28 20:23:58'),
(11, 2, 'login', 'user', 2, '127.0.0.1', '2026-11-28 20:25:29'),
(12, 3, 'login', 'user', 3, '127.0.0.1', '2026-11-28 20:25:56'),
(13, 5, 'logout', 'user', 5, '127.0.0.1', '2026-11-28 20:27:48'),
(14, 3, 'login', 'user', 3, '127.0.0.1', '2026-11-28 20:28:02');

-- --------------------------------------------------------

--
-- Table structure for table `checklist_tasks`
--

CREATE TABLE `checklist_tasks` (
  `id` int(11) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `title` varchar(200) NOT NULL,
  `subtitle` varchar(300) DEFAULT NULL,
  `sort_order` int(11) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `module_slug` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `checklist_tasks`
--

INSERT INTO `checklist_tasks` (`id`, `slug`, `title`, `subtitle`, `sort_order`, `is_active`, `module_slug`) VALUES
(1, 'activate-esim', 'Activate your UK eSIM', 'Get connected before arrival', 1, 1, 'mobile-esim'),
(2, 'shortlist-housing', 'Shortlist accommodation', 'Find your new home', 2, 1, 'housing'),
(3, 'choose-kit', 'Choose a first-night kit', 'Plan your arrival essentials', 3, 1, 'first-night-kits'),
(4, 'explore-community', 'Explore the community', 'Meet people across universities', 4, 1, 'community'),
(5, 'open-bank-account', 'Open a UK bank account', 'Get your finances sorted', 5, 1, 'banking-finance'),
(6, 'register-gp', 'Register with a GP', 'Access NHS healthcare', 6, 1, 'banking-finance'),
(7, 'plan-groceries', 'Plan your first grocery order', 'Stock up on essentials', 7, 1, 'groceries'),
(8, 'explore-events', 'Find your first event', 'Meet your community', 8, 1, 'events');

-- --------------------------------------------------------

--
-- Table structure for table `community_groups`
--

CREATE TABLE `community_groups` (
  `id` int(11) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `name` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `university` varchar(200) DEFAULT NULL,
  `owner_id` int(11) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `max_members` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `community_groups`
--

INSERT INTO `community_groups` (`id`, `slug`, `name`, `description`, `category`, `university`, `owner_id`, `is_active`, `max_members`, `created_at`) VALUES
(1, 'newcastle-south-asian-society', 'Newcastle South Asian Society', 'A community for South Asian students across Newcastle universities. Cultural events, food, festivals, and friendship.', 'cultural', 'All Newcastle universities', 3, 1, 200, '2026-11-28 19:33:46'),
(2, 'cs-study-pod-ncl', 'CS Study Pod — Newcastle Uni', 'Computer Science students at Newcastle University. Coursework help, pair programming sessions, and industry talks.', 'study', 'Newcastle University', 3, 1, 50, '2026-11-28 19:33:46'),
(3, 'international-cricket-club', 'International Cricket Club', 'Cricket for all skill levels. Regular practice sessions at Northumbria Sport, plus friendly matches.', 'sports', 'All Newcastle universities', 3, 1, 40, '2026-11-28 19:33:46'),
(4, 'postgrad-social-newcastle', 'Postgrad Social Newcastle', 'Events, pub nights, and trips for postgraduate students across all Newcastle universities.', 'social', 'All Newcastle universities', 3, 1, 150, '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `events`
--

CREATE TABLE `events` (
  `id` int(11) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `title` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `event_date` datetime NOT NULL,
  `venue` varchar(200) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `capacity` int(11) DEFAULT NULL,
  `host_id` int(11) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `data_source` enum('sample','admin') DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `events`
--

INSERT INTO `events` (`id`, `slug`, `title`, `description`, `event_date`, `venue`, `city`, `category`, `capacity`, `host_id`, `is_active`, `data_source`, `created_at`, `updated_at`) VALUES
(1, 'international-students-mixer', 'International Students Mixer', 'Sample event · Join fellow international students from across Newcastle for an evening of introductions, games, and light refreshments. A great chance to make friends before term begins.', '2026-12-12 14:03:45', 'Newcastle Students\' Union', 'Newcastle', 'mixer', 100, 3, 1, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(2, 'city-walking-tour', 'Newcastle City Walking Tour', 'Sample event · Explore Newcastle\'s historic landmarks and hidden gems on this guided walking tour. Perfect for new arrivals wanting to get to know their city.', '2026-12-19 14:03:45', 'Grey\'s Monument', 'Newcastle', 'cultural', 30, 3, 1, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(3, 'weekend-trip-lake-district', 'Weekend Trip: Lake District', 'Sample event · A sample group trip to the Lake District. Coach travel, scenic walks and group activities. Limited spots available.', '2027-01-02 14:03:45', 'Windermere, Lake District', 'Lake District', 'trip', 20, 3, 1, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(4, 'study-skills-workshop', 'Study Skills Workshop', 'Sample event · A workshop covering note-taking, referencing, and exam preparation strategies for UK universities.', '2026-12-08 14:03:45', 'Newcastle University Library', 'Newcastle', 'workshop', 50, 3, 1, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(5, 'south-asian-food-festival', 'South Asian Food Festival', 'Sample event · Celebrate South Asian culture and cuisine with live cooking demos, food stalls, and cultural performances.', '2026-12-26 14:03:45', 'Newcastle Civic Centre', 'Newcastle', 'cultural', 200, 3, 1, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(6, 'sports-day-exhibition', 'Multi-Sport Try-Out Day', 'Sample event · Try cricket, badminton, table tennis and more. All skill levels welcome. Great way to stay active and meet sporty students.', '2027-01-09 14:03:45', 'Northumbria Sport Centre', 'Newcastle', 'sports', 80, 3, 1, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `event_rsvps`
--

CREATE TABLE `event_rsvps` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `event_id` int(11) NOT NULL,
  `status` enum('confirmed','cancelled') NOT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `event_rsvps`
--

INSERT INTO `event_rsvps` (`id`, `user_id`, `event_id`, `status`, `created_at`, `updated_at`) VALUES
(1, 1, 1, 'confirmed', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(2, 2, 1, 'confirmed', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(3, 2, 4, 'confirmed', '2026-11-28 19:33:46', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `finance_guides`
--

CREATE TABLE `finance_guides` (
  `id` int(11) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `title` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `content` text DEFAULT NULL,
  `sort_order` int(11) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `finance_guides`
--

INSERT INTO `finance_guides` (`id`, `slug`, `title`, `description`, `category`, `content`, `sort_order`, `is_active`) VALUES
(1, 'choose-digital-bank', 'Choose a digital bank', 'Compare Monzo, Revolut, Starling and other digital banks popular with international students.', 'bank_setup', 'Sample guidance · Monzo and Starling are popular choices for international students as they can be opened without a UK address proof upfront. You will need: passport, UK phone number, and selfie verification.', 1, 1),
(2, 'required-documents', 'Gather required documents', 'Checklist of documents you will need for banking, tenancy, and registration.', 'documents', 'Sample guidance · You typically need: passport, visa/BRP, university acceptance letter, proof of UK address (tenancy agreement or utility bill), and your UK phone number.', 2, 1),
(3, 'student-visa-guidance', 'Student visa and BRP', 'Guidance on registering your BRP and understanding visa conditions.', 'visa', 'Sample guidance · Collect your BRP from the designated post office within 10 days of arrival. Keep a digital copy. Register with your university international office.', 3, 1),
(4, 'council-tax-exemption', 'Council tax exemption', 'How to apply for student council tax exemption.', 'council_tax', 'Sample guidance · Full-time students are exempt from council tax. Obtain a council tax exemption certificate from your university and submit it to Newcastle City Council online.', 4, 1),
(5, 'nhs-gp-registration', 'Register with an NHS GP', 'Find and register with a local GP practice.', 'nhs', 'Sample guidance · Find a GP accepting new patients via NHS.uk/find-a-gp. You will need your UK address and passport. NHS care is free for international students on a visa of 6+ months.', 5, 1);

-- --------------------------------------------------------

--
-- Table structure for table `grocery_categories`
--

CREATE TABLE `grocery_categories` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `slug` varchar(100) NOT NULL,
  `emoji` varchar(10) DEFAULT NULL,
  `sort_order` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `grocery_categories`
--

INSERT INTO `grocery_categories` (`id`, `name`, `slug`, `emoji`, `sort_order`) VALUES
(1, 'South Asian', 'south-asian', '🌶️', 1),
(2, 'East Asian', 'east-asian', '🍜', 2),
(3, 'Middle Eastern', 'middle-eastern', '🫔', 3),
(4, 'Everyday Essentials', 'everyday-essentials', '🛒', 4),
(5, 'Fresh Produce', 'fresh-produce', '🥦', 5),
(6, 'Dairy & Eggs', 'dairy-eggs', '🥚', 6);

-- --------------------------------------------------------

--
-- Table structure for table `grocery_orders`
--

CREATE TABLE `grocery_orders` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `status` enum('draft','submitted','confirmed','delivered','cancelled') NOT NULL,
  `delivery_address` text DEFAULT NULL,
  `delivery_date` date DEFAULT NULL,
  `total_gbp` decimal(10,2) DEFAULT NULL,
  `notes` text DEFAULT NULL,
  `is_demo` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `grocery_orders`
--

INSERT INTO `grocery_orders` (`id`, `user_id`, `status`, `delivery_address`, `delivery_date`, `total_gbp`, `notes`, `is_demo`, `created_at`, `updated_at`) VALUES
(1, 5, 'draft', NULL, NULL, 1.50, NULL, 1, '2026-11-28 20:27:01', '2026-11-28 20:27:01');

-- --------------------------------------------------------

--
-- Table structure for table `grocery_order_items`
--

CREATE TABLE `grocery_order_items` (
  `id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL,
  `quantity` int(11) NOT NULL,
  `unit_price_gbp` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `grocery_order_items`
--

INSERT INTO `grocery_order_items` (`id`, `order_id`, `product_id`, `quantity`, `unit_price_gbp`) VALUES
(1, 1, 22, 1, 1.50);

-- --------------------------------------------------------

--
-- Table structure for table `grocery_products`
--

CREATE TABLE `grocery_products` (
  `id` int(11) NOT NULL,
  `category_id` int(11) NOT NULL,
  `name` varchar(200) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `price` decimal(10,2) NOT NULL,
  `unit` varchar(50) DEFAULT NULL,
  `stock_qty` int(11) DEFAULT NULL,
  `is_available` tinyint(1) DEFAULT NULL,
  `dietary_tags` varchar(200) DEFAULT NULL,
  `image_path` varchar(255) DEFAULT NULL,
  `data_source` enum('sample','admin') DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `grocery_products`
--

INSERT INTO `grocery_products` (`id`, `category_id`, `name`, `slug`, `description`, `price`, `unit`, `stock_qty`, `is_available`, `dietary_tags`, `image_path`, `data_source`, `created_at`, `updated_at`) VALUES
(1, 1, 'Basmati Rice 5kg', 'basmati-rice-5kg', 'Sample product · Aged long-grain basmati rice.', 8.99, '5kg bag', 30, 1, 'vegetarian,vegan,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(2, 1, 'Lentils (Red) 1kg', 'red-lentils-1kg', 'Sample product · Split red masoor dal lentils.', 1.49, '1kg pack', 40, 1, 'vegetarian,vegan,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(3, 1, 'Naan Bread (pack of 6)', 'naan-bread-6pk', 'Sample product · Soft plain tandoori naan breads.', 1.80, '6 pack', 25, 1, 'vegetarian', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(4, 1, 'Garam Masala 100g', 'garam-masala-100g', 'Sample product · Aromatic whole-spice blend.', 1.60, '100g jar', 35, 1, 'vegetarian,vegan,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(5, 1, 'Chickpeas (4 tins)', 'chickpeas-tinned-4pk', 'Sample product · Ready-to-cook chickpeas in water.', 2.40, '4x400g', 40, 1, 'vegetarian,vegan,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(6, 2, 'Ramen Noodles (5-pack)', 'ramen-noodles-5pk', 'Sample product · Quick-cook wheat ramen noodles.', 2.50, '5 pack', 45, 1, 'vegetarian', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(7, 2, 'Soy Sauce 500ml', 'soy-sauce-500ml', 'Sample product · Naturally brewed light soy sauce.', 2.20, '500ml bottle', 35, 1, 'vegan,vegetarian', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(8, 2, 'Jasmine Rice 2kg', 'jasmine-rice-2kg', 'Sample product · Fragrant Thai jasmine rice.', 4.25, '2kg bag', 25, 1, 'vegan,vegetarian,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(9, 2, 'Toasted Sesame Oil 250ml', 'sesame-oil-250ml', 'Sample product · Rich toasted sesame oil for stir-fries.', 2.95, '250ml bottle', 20, 1, 'vegan,vegetarian,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(10, 3, 'Tahini 300g', 'tahini-300g', 'Sample product · Smooth roasted sesame seed paste.', 3.50, '300g jar', 25, 1, 'vegan,vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(11, 3, 'Hummus 400g', 'hummus-400g', 'Sample product · Classic chickpea and tahini dip.', 2.00, '400g tub', 30, 1, 'vegan,vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(12, 3, 'Wholemeal Pitta Bread (6)', 'pitta-bread-6pk', 'Sample product · Soft wholemeal pitta pockets.', 1.20, '6 pack', 35, 1, 'vegan,vegetarian,halal', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(13, 3, 'Medjool Dates 500g', 'medjool-dates-500g', 'Sample product · Sweet, soft pitted Medjool dates.', 4.80, '500g box', 20, 1, 'vegan,vegetarian,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(14, 4, 'Pasta 500g', 'pasta-500g', 'Sample product · Durum wheat penne pasta.', 1.00, '500g pack', 60, 1, 'vegan,vegetarian', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(15, 4, 'Chopped Tomatoes (4 tins)', 'chopped-tomatoes-4pk', 'Sample product · Rich Italian chopped tomatoes.', 2.50, '4x400g', 50, 1, 'vegan,vegetarian', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(16, 4, 'Chicken Breast 500g', 'chicken-breast-500g', 'Sample product · Halal-certified skinless chicken breast fillets.', 4.50, '500g pack', 25, 1, 'gluten-free,halal', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(17, 4, 'Extra Virgin Olive Oil 500ml', 'olive-oil-500ml', 'Sample product · Cold-pressed cooking and dressing oil.', 5.25, '500ml bottle', 30, 1, 'vegan,vegetarian,halal,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(18, 4, 'Wholemeal Sliced Bread 800g', 'sliced-bread-800g', 'Sample product · Medium-sliced wholemeal loaf.', 1.35, '800g loaf', 35, 1, 'vegan,vegetarian,halal', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(19, 5, 'Broccoli (each)', 'broccoli-each', 'Sample product · Fresh British broccoli head.', 0.85, 'each', 45, 1, 'vegan,vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(20, 5, 'Bananas (5-pack)', 'bananas-5pk', 'Sample product · Sweet yellow bananas.', 0.95, '5 pack', 50, 1, 'vegan,vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(21, 5, 'Red Onions 1kg', 'red-onions-1kg', 'Sample product · Crisp red cooking onions.', 1.10, '1kg net', 40, 1, 'vegan,vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(22, 5, 'Baby Spinach 240g', 'baby-spinach-240g', 'Sample product · Washed ready-to-eat baby spinach.', 1.50, '240g bag', 30, 1, 'vegan,vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(23, 6, 'Semi-skimmed Milk 2L', 'semi-skimmed-milk-2l', 'Sample product · Fresh British semi-skimmed milk.', 1.65, '2L bottle', 40, 1, 'vegetarian', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(24, 6, 'Free Range Eggs (12)', 'free-range-eggs-12', 'Sample product · Medium British free-range eggs.', 3.20, '12 eggs', 35, 1, 'vegetarian', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(25, 6, 'Greek Style Yogurt 500g', 'greek-yogurt-500g', 'Sample product · Thick and creamy natural yogurt.', 1.75, '500g pot', 25, 1, 'vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(26, 6, 'Mature Cheddar 350g', 'cheddar-cheese-350g', 'Sample product · Mature British cheddar block.', 3.00, '350g block', 30, 1, 'vegetarian,gluten-free', NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `group_memberships`
--

CREATE TABLE `group_memberships` (
  `id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `role` enum('member','moderator') NOT NULL,
  `joined_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `group_memberships`
--

INSERT INTO `group_memberships` (`id`, `group_id`, `user_id`, `role`, `joined_at`) VALUES
(1, 1, 1, 'member', '2026-11-28 19:33:46'),
(2, 2, 1, 'member', '2026-11-28 19:33:46'),
(3, 1, 2, 'member', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `gym_enquiries`
--

CREATE TABLE `gym_enquiries` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `gym_id` int(11) NOT NULL,
  `membership_option` varchar(100) DEFAULT NULL,
  `message` text DEFAULT NULL,
  `status` enum('pending','contacted','closed') DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `gym_listings`
--

CREATE TABLE `gym_listings` (
  `id` int(11) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `name` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `address` varchar(300) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `postcode` varchar(20) DEFAULT NULL,
  `facilities` text DEFAULT NULL,
  `membership_options` text DEFAULT NULL,
  `website_url` varchar(255) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `data_source` enum('sample','admin') DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `gym_listings`
--

INSERT INTO `gym_listings` (`id`, `slug`, `name`, `description`, `address`, `city`, `postcode`, `facilities`, `membership_options`, `website_url`, `is_active`, `data_source`) VALUES
(1, 'newcastle-university-sport', 'Newcastle University Sport', 'Sample listing · On-campus sport centre with swimming pool, gym, squash courts, and fitness classes. Student membership available.', 'King\'s Road, Newcastle University', 'Newcastle', 'NE1 7RU', '[\"Swimming pool\", \"100+ gym machines\", \"Squash courts\", \"Fitness classes\", \"Sauna\"]', '[{\"name\": \"Full Student Annual\", \"duration\": \"12 months\", \"price_gbp\": \"240.00\", \"notes\": \"Sample price \\u00b7 all facilities included\"}, {\"name\": \"Student Monthly\", \"duration\": \"1 month\", \"price_gbp\": \"28.00\", \"notes\": \"Sample price \\u00b7 rolling\"}]', NULL, 1, 'sample'),
(2, 'pure-gym-newcastle', 'PureGym Newcastle City', 'Sample listing · 24/7 budget gym in Newcastle city centre. No joining fee, flexible memberships. Over 200 pieces of equipment.', '32 New Bridge Street West', 'Newcastle', 'NE1 8AS', '[\"24/7 access\", \"200+ equipment pieces\", \"Free weights area\", \"Cardio machines\", \"Classes included\"]', '[{\"name\": \"Monthly No Contract\", \"duration\": \"1 month\", \"price_gbp\": \"21.99\", \"notes\": \"Sample price\"}, {\"name\": \"Annual\", \"duration\": \"12 months\", \"price_gbp\": \"189.00\", \"notes\": \"Sample price\"}]', NULL, 1, 'sample'),
(3, 'northumbria-sport', 'Northumbria Sport', 'Sample listing · Award-winning sport centre at Northumbria University. World-class facilities including athletics track and climbing wall.', 'Northumberland Road', 'Newcastle', 'NE1 8ST', '[\"Athletics track\", \"Climbing wall\", \"Olympic lifting\", \"Fitness studio\", \"Swimming\"]', '[{\"name\": \"Northumbria Student\", \"duration\": \"12 months\", \"price_gbp\": \"210.00\", \"notes\": \"Sample price\"}, {\"name\": \"Community Monthly\", \"duration\": \"1 month\", \"price_gbp\": \"35.00\", \"notes\": \"Sample price\"}]', NULL, 1, 'sample');

-- --------------------------------------------------------

--
-- Table structure for table `housing_favourites`
--

CREATE TABLE `housing_favourites` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `listing_id` int(11) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `housing_favourites`
--

INSERT INTO `housing_favourites` (`id`, `user_id`, `listing_id`, `created_at`) VALUES
(1, 1, 1, '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `housing_listings`
--

CREATE TABLE `housing_listings` (
  `id` int(11) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `title` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `address` varchar(300) DEFAULT NULL,
  `area` varchar(100) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `postcode` varchar(20) DEFAULT NULL,
  `room_type` enum('studio','ensuite','shared','house_share') NOT NULL,
  `rent_pcm` decimal(10,2) NOT NULL,
  `bedrooms` int(11) DEFAULT NULL,
  `bathrooms` int(11) DEFAULT NULL,
  `amenities` text DEFAULT NULL,
  `images` text DEFAULT NULL,
  `available_from` date DEFAULT NULL,
  `available_to` date DEFAULT NULL,
  `is_verified` tinyint(1) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_by_id` int(11) DEFAULT NULL,
  `data_source` enum('sample','admin','live_provider') DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `housing_listings`
--

INSERT INTO `housing_listings` (`id`, `slug`, `title`, `description`, `address`, `area`, `city`, `postcode`, `room_type`, `rent_pcm`, `bedrooms`, `bathrooms`, `amenities`, `images`, `available_from`, `available_to`, `is_verified`, `is_active`, `created_by_id`, `data_source`, `created_at`, `updated_at`) VALUES
(1, 'jesmond-ensuite-room', 'En-suite Room in Jesmond Victorian House', 'Sample listing · Spacious en-suite room in a well-maintained Victorian terraced house. Close to Newcastle University and Jesmond Metro station. Shared kitchen and lounge.', '14 Osborne Road', 'Jesmond', 'Newcastle', 'NE2 2AA', 'ensuite', 650.00, 1, 1, '[\"WiFi\", \"Bills included\", \"Metro nearby\", \"Furnished\", \"Washing machine\"]', '[]', '2025-09-01', NULL, 1, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(2, 'heaton-house-share', 'House Share in Heaton — 4 Bedrooms', 'Sample listing · Modern 4-bedroom house share in popular Heaton area. Large shared kitchen, garden, and fast broadband. 15 minutes from city centre by bus.', '32 Cardigan Terrace', 'Heaton', 'Newcastle', 'NE6 5NZ', 'house_share', 520.00, 4, 2, '[\"WiFi\", \"Garden\", \"Bus nearby\", \"Furnished\", \"Washing machine\"]', '[]', '2025-09-01', NULL, 1, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(3, 'city-centre-studio', 'Self-contained Studio in City Centre', 'Sample listing · Compact studio apartment in Newcastle city centre. Fully self-contained with kitchenette and shower room. Ideal for single students wanting independence.', '8 Pilgrim Street', 'City Centre', 'Newcastle', 'NE1 6QG', 'studio', 850.00, 0, 1, '[\"WiFi\", \"Bills included\", \"City centre\", \"Furnished\", \"Gym access\"]', '[]', '2025-08-15', NULL, 1, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(4, 'sandyford-shared-room', 'Shared Room in Sandyford Student House', 'Sample listing · Budget-friendly shared room in a large student house. Great social atmosphere. Close to Northumbria University campus.', '5 Forsyth Road', 'Sandyford', 'Newcastle', 'NE2 3DH', 'shared', 380.00, 6, 2, '[\"WiFi\", \"Northumbria nearby\", \"Furnished\", \"Shared kitchen\"]', '[]', '2025-09-01', NULL, 0, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(5, 'arthurs-hill-ensuite', 'En-suite Room in Arthur\'s Hill', 'Sample listing · Well-maintained en-suite room in a friendly student house. Quiet residential area with good transport links. Recently refurbished bathroom.', '19 Stanhope Street', 'Arthur\'s Hill', 'Newcastle', 'NE4 5NA', 'ensuite', 580.00, 5, 3, '[\"WiFi\", \"Bills included\", \"Furnished\", \"Near bus routes\"]', '[]', '2025-09-15', NULL, 1, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(6, 'fenham-house-share', 'Large House Share in Fenham', 'Sample listing · Spacious 5-bedroom house share in Fenham. Large garden and communal areas. Good value for money with all bills included.', '67 Claremont Road', 'Fenham', 'Newcastle', 'NE4 9AG', 'house_share', 490.00, 5, 2, '[\"WiFi\", \"Bills included\", \"Garden\", \"Furnished\", \"Parking\"]', '[]', '2025-09-01', NULL, 0, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(7, 'spital-tongues-studio', 'Studio Apartment near RVI', 'Sample listing · Self-contained studio near the Royal Victoria Infirmary. Quiet area, ideal for medical or science students. Bike storage available.', '3 Richardson Road', 'Spital Tongues', 'Newcastle', 'NE2 4AX', 'studio', 720.00, 0, 1, '[\"WiFi\", \"Bike storage\", \"Quiet area\", \"Furnished\"]', '[]', '2025-08-01', NULL, 1, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(8, 'benton-house-share', 'Modern House Share in Benton', 'Sample listing · Modern newly-built house share in Benton. Metro line nearby for easy commute. Great for students wanting suburban living.', '12 Front Street', 'Benton', 'Newcastle', 'NE7 7EL', 'house_share', 460.00, 4, 2, '[\"WiFi\", \"Metro nearby\", \"Modern fixtures\", \"Furnished\", \"Driveway\"]', '[]', '2025-10-01', NULL, 1, 1, NULL, 'sample', '2026-11-28 19:33:46', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `kit_categories`
--

CREATE TABLE `kit_categories` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `slug` varchar(100) NOT NULL,
  `description` text DEFAULT NULL,
  `emoji` varchar(10) DEFAULT NULL,
  `sort_order` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `kit_categories`
--

INSERT INTO `kit_categories` (`id`, `name`, `slug`, `description`, `emoji`, `sort_order`) VALUES
(1, 'Sleep Kit', 'sleep-kit', 'Everything for your first night\'s sleep.', '🛏️', 1),
(2, 'Kitchen Starter', 'kitchen-starter', 'Essential cooking and eating items.', '🍳', 2),
(3, 'Study Essentials', 'study-essentials', 'Desk and study basics.', '📚', 3),
(4, 'Bathroom Kit', 'bathroom-kit', 'Towels and bathroom essentials.', '🚿', 4);

-- --------------------------------------------------------

--
-- Table structure for table `kit_items`
--

CREATE TABLE `kit_items` (
  `id` int(11) NOT NULL,
  `category_id` int(11) NOT NULL,
  `name` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `price_gbp` decimal(10,2) NOT NULL,
  `stock_qty` int(11) DEFAULT NULL,
  `is_available` tinyint(1) DEFAULT NULL,
  `image_path` varchar(255) DEFAULT NULL,
  `data_source` enum('sample','admin') DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `kit_items`
--

INSERT INTO `kit_items` (`id`, `category_id`, `name`, `description`, `price_gbp`, `stock_qty`, `is_available`, `image_path`, `data_source`) VALUES
(1, 1, 'Pillow', 'Sample item · Soft hollowfibre pillow for a comfortable first night.', 8.99, 20, 1, NULL, 'sample'),
(2, 1, 'Single Duvet 10.5 tog', 'Sample item · All-season 10.5 tog single duvet.', 18.99, 20, 1, NULL, 'sample'),
(3, 1, 'Duvet Cover Set', 'Sample item · Polycotton single duvet cover and pillowcase.', 14.99, 20, 1, NULL, 'sample'),
(4, 1, 'Mattress Protector', 'Sample item · Quilted single fitted mattress protector.', 9.99, 20, 1, NULL, 'sample'),
(5, 2, 'Kettle', 'Sample item · Fast-boil 1.7L cordless electric kettle (UK plug).', 14.99, 20, 1, NULL, 'sample'),
(6, 2, 'Mug set x4', 'Sample item · Four durable ceramic mugs.', 7.99, 20, 1, NULL, 'sample'),
(7, 2, 'Plate set x4', 'Sample item · Four dinner plates, microwave and dishwasher safe.', 11.99, 20, 1, NULL, 'sample'),
(8, 2, 'Cutlery set x4', 'Sample item · 16-piece stainless steel cutlery set.', 8.99, 20, 1, NULL, 'sample'),
(9, 2, 'Non-stick frying pan', 'Sample item · 24cm non-stick frying pan suitable for all hobs.', 12.99, 20, 1, NULL, 'sample'),
(10, 3, 'Desk lamp', 'Sample item · Adjustable LED desk lamp with UK plug.', 16.99, 20, 1, NULL, 'sample'),
(11, 3, 'A4 notepad 3-pack', 'Sample item · Three lined A4 refill pads.', 4.99, 20, 1, NULL, 'sample'),
(12, 3, 'Pen set', 'Sample item · Pack of smooth ballpoint pens and highlighters.', 3.99, 20, 1, NULL, 'sample'),
(13, 3, 'Planner', 'Sample item · Academic year weekly desk planner.', 6.99, 20, 1, NULL, 'sample'),
(14, 4, 'Bath towel x2', 'Sample item · Two soft 100% cotton bath towels.', 12.99, 20, 1, NULL, 'sample'),
(15, 4, 'Hand towel x2', 'Sample item · Two matching cotton hand towels.', 6.99, 20, 1, NULL, 'sample'),
(16, 4, 'Shower caddy', 'Sample item · Portable plastic shower basket for shared bathrooms.', 7.99, 20, 1, NULL, 'sample'),
(17, 4, 'Bath mat', 'Sample item · Non-slip absorbent cotton bath mat.', 8.49, 20, 1, NULL, 'sample');

-- --------------------------------------------------------

--
-- Table structure for table `kit_orders`
--

CREATE TABLE `kit_orders` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `status` enum('draft','submitted','confirmed','delivered','cancelled') NOT NULL,
  `delivery_address` text DEFAULT NULL,
  `delivery_date` date DEFAULT NULL,
  `delivery_window` varchar(50) DEFAULT NULL,
  `total_gbp` decimal(10,2) DEFAULT NULL,
  `is_demo` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `kit_orders`
--

INSERT INTO `kit_orders` (`id`, `user_id`, `status`, `delivery_address`, `delivery_date`, `delivery_window`, `total_gbp`, `is_demo`, `created_at`, `updated_at`) VALUES
(1, 2, 'draft', NULL, NULL, NULL, 23.98, 1, '2026-11-28 19:33:46', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `kit_order_items`
--

CREATE TABLE `kit_order_items` (
  `id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `item_id` int(11) NOT NULL,
  `quantity` int(11) NOT NULL,
  `unit_price_gbp` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `kit_order_items`
--

INSERT INTO `kit_order_items` (`id`, `order_id`, `item_id`, `quantity`, `unit_price_gbp`) VALUES
(1, 1, 1, 1, 8.99),
(2, 1, 5, 1, 14.99);

-- --------------------------------------------------------

--
-- Table structure for table `notifications`
--

CREATE TABLE `notifications` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `title` varchar(200) NOT NULL,
  `body` text DEFAULT NULL,
  `category` varchar(50) DEFAULT NULL,
  `is_read` tinyint(1) DEFAULT NULL,
  `action_url` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `notifications`
--

INSERT INTO `notifications` (`id`, `user_id`, `title`, `body`, `category`, `is_read`, `action_url`, `created_at`) VALUES
(1, 1, '🏠 Housing shortlist saved — Jesmond listing saved to your favourites.', 'You saved En-suite Room in Jesmond Victorian House to your shortlist.', 'housing', 1, '/housing/', '2026-11-28 19:33:46'),
(2, 1, '📅 RSVP confirmed — International Students Mixer on 12 Dec 2026.', 'Your spot is confirmed at Newcastle Students\' Union.', 'event', 0, '/events/', '2026-11-28 19:33:46'),
(3, 1, '✅ Welcome to UniGuide! Start by completing your arrival checklist.', 'Track your pre-arrival and first-week tasks from your dashboard.', 'system', 1, '/dashboard/', '2026-11-28 19:33:46'),
(4, 2, '📦 Kit basket ready — 2 items in your first-night kit basket.', 'Pillow and Kettle are waiting in your draft first-night kit order.', 'order', 0, '/kits/', '2026-11-28 19:33:46'),
(5, 2, '📅 RSVP confirmed — International Students Mixer.', 'Your spot is confirmed at Newcastle Students\' Union.', 'event', 0, '/events/', '2026-11-28 19:33:46'),
(6, 2, '📅 RSVP confirmed — Study Skills Workshop.', 'Your spot is confirmed at Newcastle University Library.', 'event', 0, '/events/', '2026-11-28 19:33:46'),
(7, 2, '✅ Welcome to UniGuide!', 'Your account is ready. Start by completing your arrival checklist.', 'system', 1, '/dashboard/', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `profiles`
--

CREATE TABLE `profiles` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `display_name` varchar(100) NOT NULL,
  `university` varchar(200) DEFAULT NULL,
  `course` varchar(200) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `arrival_date` date DEFAULT NULL,
  `bio` text DEFAULT NULL,
  `language_preference` varchar(10) DEFAULT NULL,
  `dietary_preference` varchar(50) DEFAULT NULL,
  `accessibility_needs` text DEFAULT NULL,
  `notify_events` tinyint(1) DEFAULT NULL,
  `notify_housing` tinyint(1) DEFAULT NULL,
  `notify_orders` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `profiles`
--

INSERT INTO `profiles` (`id`, `user_id`, `display_name`, `university`, `course`, `city`, `arrival_date`, `bio`, `language_preference`, `dietary_preference`, `accessibility_needs`, `notify_events`, `notify_housing`, `notify_orders`, `created_at`, `updated_at`) VALUES
(1, 1, 'Alex Johnson', 'Newcastle University', 'Computer Science', 'Newcastle', '2025-09-15', NULL, 'en', 'vegetarian', NULL, 1, 1, 1, '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(2, 2, 'Sam Patel', 'Northumbria University', 'Business Management', 'Newcastle', '2025-09-20', NULL, 'en', 'halal', NULL, 1, 1, 1, '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(3, 3, 'UniGuide Admin', NULL, NULL, 'Newcastle', NULL, NULL, 'en', NULL, NULL, 1, 1, 1, '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(4, 4, 'Adhiban R', NULL, NULL, 'Newcastle', NULL, NULL, 'en', NULL, NULL, 1, 1, 1, '2026-11-28 19:42:15', '2026-11-28 19:42:15'),
(5, 5, 'ca255213229 M.C.A.', NULL, NULL, 'Newcastle', NULL, NULL, 'en', NULL, NULL, 1, 1, 1, '2026-11-28 19:55:12', '2026-11-28 19:55:12');

-- --------------------------------------------------------

--
-- Table structure for table `support_tickets`
--

CREATE TABLE `support_tickets` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `subject` varchar(200) NOT NULL,
  `body` text NOT NULL,
  `category` varchar(50) DEFAULT NULL,
  `status` enum('open','in_review','resolved','closed') NOT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `support_tickets`
--

INSERT INTO `support_tickets` (`id`, `user_id`, `subject`, `body`, `category`, `status`, `created_at`, `updated_at`) VALUES
(1, 1, 'Question about housing viewing requests', 'Sample ticket · I would like to know more about how the viewing request process works.', 'housing', 'open', '2026-11-28 19:33:46', '2026-11-28 19:33:46');

-- --------------------------------------------------------

--
-- Table structure for table `ticket_replies`
--

CREATE TABLE `ticket_replies` (
  `id` int(11) NOT NULL,
  `ticket_id` int(11) NOT NULL,
  `author_id` int(11) DEFAULT NULL,
  `body` text NOT NULL,
  `is_staff` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `transit_info`
--

CREATE TABLE `transit_info` (
  `id` int(11) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `title` varchar(200) NOT NULL,
  `description` text DEFAULT NULL,
  `pass_type` varchar(100) DEFAULT NULL,
  `provider` varchar(100) DEFAULT NULL,
  `student_price_gbp` decimal(10,2) DEFAULT NULL,
  `standard_price_gbp` decimal(10,2) DEFAULT NULL,
  `validity` varchar(50) DEFAULT NULL,
  `purchase_url` varchar(255) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `data_source` enum('sample','manual') DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `transit_info`
--

INSERT INTO `transit_info` (`id`, `slug`, `title`, `description`, `pass_type`, `provider`, `student_price_gbp`, `standard_price_gbp`, `validity`, `purchase_url`, `city`, `is_active`, `data_source`) VALUES
(1, 'tyne-and-wear-metro-pass', 'Tyne & Wear Metro Student Pass', 'Sample transit info · The Tyne and Wear Metro serves Newcastle, Gateshead, Sunderland and the coast. Student discount available with valid university ID.', 'metro', 'Nexus', 60.00, 80.00, 'Monthly', 'https://www.nexus.org.uk/', 'Newcastle', 1, 'sample'),
(2, 'go-north-east-student-pass', 'Go North East Student Bus Pass', 'Sample transit info · Unlimited bus travel across Newcastle and surrounding areas. Requires proof of student status.', 'bus', 'Go North East', 45.00, 65.00, 'Monthly', 'https://www.gonortheast.co.uk/', 'Newcastle', 1, 'sample'),
(3, 'national-railcard-16-25', '16-25 Railcard', 'Sample transit info · Gives 1/3 off train fares across Great Britain for a year. Great for weekend trips and travel to other UK cities.', 'national_rail', 'National Rail', 30.00, 30.00, 'Annual', 'https://www.16-25railcard.co.uk/', 'Newcastle', 1, 'sample');

-- --------------------------------------------------------

--
-- Table structure for table `travel_enquiries`
--

CREATE TABLE `travel_enquiries` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `enquiry_type` enum('airport_transfer','city_pass','tour') NOT NULL,
  `airport` varchar(100) DEFAULT NULL,
  `arrival_date` date DEFAULT NULL,
  `arrival_time` varchar(10) DEFAULT NULL,
  `destination` varchar(200) DEFAULT NULL,
  `passengers` int(11) DEFAULT NULL,
  `notes` text DEFAULT NULL,
  `status` enum('pending','confirmed','cancelled') DEFAULT NULL,
  `is_demo` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `universities`
--

CREATE TABLE `universities` (
  `id` int(11) NOT NULL,
  `name` varchar(200) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `city` varchar(100) DEFAULT NULL,
  `website_url` varchar(255) DEFAULT NULL,
  `is_active` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `universities`
--

INSERT INTO `universities` (`id`, `name`, `slug`, `city`, `website_url`, `is_active`) VALUES
(1, 'Newcastle University', 'newcastle-university', 'Newcastle', 'https://www.ncl.ac.uk', 1),
(2, 'Northumbria University', 'northumbria-university', 'Newcastle', 'https://www.northumbria.ac.uk', 1),
(3, 'Durham University', 'durham-university', 'Durham', 'https://www.dur.ac.uk', 1),
(4, 'Sunderland University', 'sunderland-university', 'Sunderland', 'https://www.sunderland.ac.uk', 1);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `email` varchar(254) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role` enum('student','admin') NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `email`, `password_hash`, `role`, `is_active`, `created_at`, `updated_at`) VALUES
(1, 'alex.student@uniguide.local', 'scrypt:32768:8:1$s72BEJhGHcxBAOzC$3f82a10e39d8ff79146557c7f90d3341f4b0586664325f186e31dbeaff3d8da606d1c10619140ed2a55d0bdfdc6495cc5801c60ee996842bfaaf7a20b87df0f8', 'student', 1, '2026-11-28 19:33:45', '2026-11-28 19:33:45'),
(2, 'sam.student@uniguide.local', 'scrypt:32768:8:1$hC5TRwTyBOyNIToT$210a32ce32473c6b1ad2239f4f4cd0ca5d82911dea90c5f213eef57fa4ed3f77f228b3665f961e57f157990986301592b4c3f534b33457fe06a052ee3ba12944', 'student', 1, '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(3, 'admin@uniguide.local', 'scrypt:32768:8:1$BeUwfOcNehYqIgXK$1a96843ad8e1ae25bbacf9322a0d406d1975cfc6a293ef2645e50be1892dd192138bc7e81c1b26d62564e4e70e4f536a1fda6882cdb018eb139b74ab8ac30f31', 'admin', 1, '2026-11-28 19:33:46', '2026-11-28 19:33:46'),
(4, 'rajeshadhiban2005@gmail.com', 'scrypt:32768:8:1$RuvmrjWS9sdiaDxu$453a7740afdb1845c44a9c7082b13dcb60b2c82252351e7581535d4229f0cb200d247a4dc737634a3472b2c3f7ed19eca1f6a4f5b2a6b1135ee67aed1c883860', 'student', 1, '2026-11-28 19:42:15', '2026-11-28 19:42:15'),
(5, 'ca255213229@bhc.edu.in', 'scrypt:32768:8:1$8wqkrZ8htj2mGU8E$f1129a0d3d10d1bf7fd659c4247fdd656010f23ee17b354775449f276ff58679458a58aaa10d816136ea567ccbab43103d5d42a38a7416ed7f40ed9cbdfb4e8d', 'student', 1, '2026-11-28 19:55:12', '2026-11-28 19:55:12');

-- --------------------------------------------------------

--
-- Table structure for table `user_checklist_items`
--

CREATE TABLE `user_checklist_items` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `task_id` int(11) NOT NULL,
  `is_complete` tinyint(1) DEFAULT NULL,
  `completed_at` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `user_checklist_items`
--

INSERT INTO `user_checklist_items` (`id`, `user_id`, `task_id`, `is_complete`, `completed_at`) VALUES
(1, 1, 1, 1, '2026-11-28 14:03:45'),
(2, 1, 2, 1, '2026-11-28 14:03:45'),
(3, 1, 3, 1, '2026-11-28 14:03:45'),
(4, 2, 1, 1, '2026-11-28 14:03:45'),
(5, 3, 1, 0, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `user_finance_progress`
--

CREATE TABLE `user_finance_progress` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `guide_id` int(11) NOT NULL,
  `is_complete` tinyint(1) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `user_finance_progress`
--

INSERT INTO `user_finance_progress` (`id`, `user_id`, `guide_id`, `is_complete`) VALUES
(1, 1, 1, 1),
(2, 1, 2, 1),
(3, 2, 1, 1);

-- --------------------------------------------------------

--
-- Table structure for table `viewing_requests`
--

CREATE TABLE `viewing_requests` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `listing_id` int(11) NOT NULL,
  `preferred_date` date DEFAULT NULL,
  `message` text DEFAULT NULL,
  `status` enum('pending','confirmed','declined','cancelled') NOT NULL,
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `alembic_version`
--
ALTER TABLE `alembic_version`
  ADD PRIMARY KEY (`version_num`);

--
-- Indexes for table `audit_logs`
--
ALTER TABLE `audit_logs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `checklist_tasks`
--
ALTER TABLE `checklist_tasks`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_checklist_tasks_slug` (`slug`);

--
-- Indexes for table `community_groups`
--
ALTER TABLE `community_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_community_groups_slug` (`slug`),
  ADD KEY `owner_id` (`owner_id`);

--
-- Indexes for table `events`
--
ALTER TABLE `events`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_events_slug` (`slug`),
  ADD KEY `host_id` (`host_id`);

--
-- Indexes for table `event_rsvps`
--
ALTER TABLE `event_rsvps`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`,`event_id`),
  ADD KEY `event_id` (`event_id`);

--
-- Indexes for table `finance_guides`
--
ALTER TABLE `finance_guides`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_finance_guides_slug` (`slug`);

--
-- Indexes for table `grocery_categories`
--
ALTER TABLE `grocery_categories`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_grocery_categories_slug` (`slug`);

--
-- Indexes for table `grocery_orders`
--
ALTER TABLE `grocery_orders`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `grocery_order_items`
--
ALTER TABLE `grocery_order_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `product_id` (`product_id`);

--
-- Indexes for table `grocery_products`
--
ALTER TABLE `grocery_products`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_grocery_products_slug` (`slug`),
  ADD KEY `category_id` (`category_id`);

--
-- Indexes for table `group_memberships`
--
ALTER TABLE `group_memberships`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `group_id` (`group_id`,`user_id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `gym_enquiries`
--
ALTER TABLE `gym_enquiries`
  ADD PRIMARY KEY (`id`),
  ADD KEY `gym_id` (`gym_id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `gym_listings`
--
ALTER TABLE `gym_listings`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_gym_listings_slug` (`slug`);

--
-- Indexes for table `housing_favourites`
--
ALTER TABLE `housing_favourites`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`,`listing_id`),
  ADD KEY `listing_id` (`listing_id`);

--
-- Indexes for table `housing_listings`
--
ALTER TABLE `housing_listings`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_housing_listings_slug` (`slug`),
  ADD KEY `created_by_id` (`created_by_id`);

--
-- Indexes for table `kit_categories`
--
ALTER TABLE `kit_categories`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_kit_categories_slug` (`slug`);

--
-- Indexes for table `kit_items`
--
ALTER TABLE `kit_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `category_id` (`category_id`);

--
-- Indexes for table `kit_orders`
--
ALTER TABLE `kit_orders`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `kit_order_items`
--
ALTER TABLE `kit_order_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `item_id` (`item_id`),
  ADD KEY `order_id` (`order_id`);

--
-- Indexes for table `notifications`
--
ALTER TABLE `notifications`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `profiles`
--
ALTER TABLE `profiles`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `support_tickets`
--
ALTER TABLE `support_tickets`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `ticket_replies`
--
ALTER TABLE `ticket_replies`
  ADD PRIMARY KEY (`id`),
  ADD KEY `author_id` (`author_id`),
  ADD KEY `ticket_id` (`ticket_id`);

--
-- Indexes for table `transit_info`
--
ALTER TABLE `transit_info`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_transit_info_slug` (`slug`);

--
-- Indexes for table `travel_enquiries`
--
ALTER TABLE `travel_enquiries`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `universities`
--
ALTER TABLE `universities`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_universities_slug` (`slug`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_users_email` (`email`);

--
-- Indexes for table `user_checklist_items`
--
ALTER TABLE `user_checklist_items`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`,`task_id`),
  ADD KEY `task_id` (`task_id`);

--
-- Indexes for table `user_finance_progress`
--
ALTER TABLE `user_finance_progress`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`,`guide_id`),
  ADD KEY `guide_id` (`guide_id`);

--
-- Indexes for table `viewing_requests`
--
ALTER TABLE `viewing_requests`
  ADD PRIMARY KEY (`id`),
  ADD KEY `listing_id` (`listing_id`),
  ADD KEY `user_id` (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `audit_logs`
--
ALTER TABLE `audit_logs`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- AUTO_INCREMENT for table `checklist_tasks`
--
ALTER TABLE `checklist_tasks`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `community_groups`
--
ALTER TABLE `community_groups`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `events`
--
ALTER TABLE `events`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `event_rsvps`
--
ALTER TABLE `event_rsvps`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `finance_guides`
--
ALTER TABLE `finance_guides`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `grocery_categories`
--
ALTER TABLE `grocery_categories`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `grocery_orders`
--
ALTER TABLE `grocery_orders`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `grocery_order_items`
--
ALTER TABLE `grocery_order_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `grocery_products`
--
ALTER TABLE `grocery_products`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;

--
-- AUTO_INCREMENT for table `group_memberships`
--
ALTER TABLE `group_memberships`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `gym_enquiries`
--
ALTER TABLE `gym_enquiries`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `gym_listings`
--
ALTER TABLE `gym_listings`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `housing_favourites`
--
ALTER TABLE `housing_favourites`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `housing_listings`
--
ALTER TABLE `housing_listings`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `kit_categories`
--
ALTER TABLE `kit_categories`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `kit_items`
--
ALTER TABLE `kit_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `kit_orders`
--
ALTER TABLE `kit_orders`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `kit_order_items`
--
ALTER TABLE `kit_order_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `notifications`
--
ALTER TABLE `notifications`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `profiles`
--
ALTER TABLE `profiles`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `support_tickets`
--
ALTER TABLE `support_tickets`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `ticket_replies`
--
ALTER TABLE `ticket_replies`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `transit_info`
--
ALTER TABLE `transit_info`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `travel_enquiries`
--
ALTER TABLE `travel_enquiries`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `universities`
--
ALTER TABLE `universities`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `user_checklist_items`
--
ALTER TABLE `user_checklist_items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `user_finance_progress`
--
ALTER TABLE `user_finance_progress`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `viewing_requests`
--
ALTER TABLE `viewing_requests`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `audit_logs`
--
ALTER TABLE `audit_logs`
  ADD CONSTRAINT `audit_logs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL;

--
-- Constraints for table `community_groups`
--
ALTER TABLE `community_groups`
  ADD CONSTRAINT `community_groups_ibfk_1` FOREIGN KEY (`owner_id`) REFERENCES `users` (`id`) ON DELETE SET NULL;

--
-- Constraints for table `events`
--
ALTER TABLE `events`
  ADD CONSTRAINT `events_ibfk_1` FOREIGN KEY (`host_id`) REFERENCES `users` (`id`) ON DELETE SET NULL;

--
-- Constraints for table `event_rsvps`
--
ALTER TABLE `event_rsvps`
  ADD CONSTRAINT `event_rsvps_ibfk_1` FOREIGN KEY (`event_id`) REFERENCES `events` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `event_rsvps_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `grocery_orders`
--
ALTER TABLE `grocery_orders`
  ADD CONSTRAINT `grocery_orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `grocery_order_items`
--
ALTER TABLE `grocery_order_items`
  ADD CONSTRAINT `grocery_order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `grocery_orders` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `grocery_order_items_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `grocery_products` (`id`);

--
-- Constraints for table `grocery_products`
--
ALTER TABLE `grocery_products`
  ADD CONSTRAINT `grocery_products_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `grocery_categories` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `group_memberships`
--
ALTER TABLE `group_memberships`
  ADD CONSTRAINT `group_memberships_ibfk_1` FOREIGN KEY (`group_id`) REFERENCES `community_groups` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `group_memberships_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `gym_enquiries`
--
ALTER TABLE `gym_enquiries`
  ADD CONSTRAINT `gym_enquiries_ibfk_1` FOREIGN KEY (`gym_id`) REFERENCES `gym_listings` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `gym_enquiries_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `housing_favourites`
--
ALTER TABLE `housing_favourites`
  ADD CONSTRAINT `housing_favourites_ibfk_1` FOREIGN KEY (`listing_id`) REFERENCES `housing_listings` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `housing_favourites_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `housing_listings`
--
ALTER TABLE `housing_listings`
  ADD CONSTRAINT `housing_listings_ibfk_1` FOREIGN KEY (`created_by_id`) REFERENCES `users` (`id`) ON DELETE SET NULL;

--
-- Constraints for table `kit_items`
--
ALTER TABLE `kit_items`
  ADD CONSTRAINT `kit_items_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `kit_categories` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `kit_orders`
--
ALTER TABLE `kit_orders`
  ADD CONSTRAINT `kit_orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `kit_order_items`
--
ALTER TABLE `kit_order_items`
  ADD CONSTRAINT `kit_order_items_ibfk_1` FOREIGN KEY (`item_id`) REFERENCES `kit_items` (`id`),
  ADD CONSTRAINT `kit_order_items_ibfk_2` FOREIGN KEY (`order_id`) REFERENCES `kit_orders` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `notifications`
--
ALTER TABLE `notifications`
  ADD CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `profiles`
--
ALTER TABLE `profiles`
  ADD CONSTRAINT `profiles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `support_tickets`
--
ALTER TABLE `support_tickets`
  ADD CONSTRAINT `support_tickets_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `ticket_replies`
--
ALTER TABLE `ticket_replies`
  ADD CONSTRAINT `ticket_replies_ibfk_1` FOREIGN KEY (`author_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
  ADD CONSTRAINT `ticket_replies_ibfk_2` FOREIGN KEY (`ticket_id`) REFERENCES `support_tickets` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `travel_enquiries`
--
ALTER TABLE `travel_enquiries`
  ADD CONSTRAINT `travel_enquiries_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `user_checklist_items`
--
ALTER TABLE `user_checklist_items`
  ADD CONSTRAINT `user_checklist_items_ibfk_1` FOREIGN KEY (`task_id`) REFERENCES `checklist_tasks` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `user_checklist_items_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `user_finance_progress`
--
ALTER TABLE `user_finance_progress`
  ADD CONSTRAINT `user_finance_progress_ibfk_1` FOREIGN KEY (`guide_id`) REFERENCES `finance_guides` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `user_finance_progress_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `viewing_requests`
--
ALTER TABLE `viewing_requests`
  ADD CONSTRAINT `viewing_requests_ibfk_1` FOREIGN KEY (`listing_id`) REFERENCES `housing_listings` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `viewing_requests_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
