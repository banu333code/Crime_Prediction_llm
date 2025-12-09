-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Feb 10, 2023 at 08:33 AM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `1onlinecrimedb`
--

-- --------------------------------------------------------

--
-- Table structure for table `crimetb`
--

CREATE TABLE `crimetb` (
  `id` bigint(10) NOT NULL,
  `OfficerName` varchar(250) NOT NULL,
  `StationNo` varchar(250) NOT NULL,
  `Date` varchar(250) NOT NULL,
  `Applicant` varchar(250) NOT NULL,
  `ApAddress` varchar(500) NOT NULL,
  `Respondent` varchar(250) NOT NULL,
  `CaseInfo` varchar(500) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `crimetb`
--

INSERT INTO `crimetb` (`id`, `OfficerName`, `StationNo`, `Date`, `Applicant`, `ApAddress`, `Respondent`, `CaseInfo`) VALUES
(0, 'san', 'K4567', '2023-02-10', 'san', 'no 6 trichy', 'asfa', 'theft'),
(0, 'san', 'K4567', '2023-02-10', 'san', 'sdg', 'accident', 'asfsa');

-- --------------------------------------------------------

--
-- Table structure for table `evidancetb`
--

CREATE TABLE `evidancetb` (
  `id` bigint(10) NOT NULL,
  `OfficerName` varchar(250) NOT NULL,
  `StationNo` varchar(250) NOT NULL,
  `FIRNumber` varchar(250) NOT NULL,
  `Date` varchar(250) NOT NULL,
  `EvidenceName` varchar(250) NOT NULL,
  `location` varchar(500) NOT NULL,
  `info` varchar(250) NOT NULL,
  `Image` varchar(250) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `evidancetb`
--

INSERT INTO `evidancetb` (`id`, `OfficerName`, `StationNo`, `FIRNumber`, `Date`, `EvidenceName`, `location`, `info`, `Image`) VALUES
(0, 'san', 'K4567', 'FIR456', '2023-02-10', 'knife', 'asf', 'asf', ''),
(0, 'san', 'K4567', 'FIR458', '2023-02-10', 'knife', 'asgfsd', 'dsgd', '9394.png');

-- --------------------------------------------------------

--
-- Table structure for table `firtb`
--

CREATE TABLE `firtb` (
  `id` bigint(10) NOT NULL,
  `OfficerName` varchar(250) NOT NULL,
  `StationNo` varchar(250) NOT NULL,
  `FIRNumber` varchar(250) NOT NULL,
  `Date` varchar(250) NOT NULL,
  `Applicant` varchar(250) NOT NULL,
  `ApAddress` varchar(500) NOT NULL,
  `Respondent` varchar(250) NOT NULL,
  `CaseInfo` varchar(500) NOT NULL,
  `Section` bigint(250) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `firtb`
--

INSERT INTO `firtb` (`id`, `OfficerName`, `StationNo`, `FIRNumber`, `Date`, `Applicant`, `ApAddress`, `Respondent`, `CaseInfo`, `Section`) VALUES
(0, 'san', 'K4567', 'FIR456', '2023-01-20', 'san', 'no 6  trichy', 'sangeeth', 'theft', 0),
(0, 'san', 'K4567', 'FIR458', '2023-02-10', 'san', 'sfsd', 'sangeeth', 'theft', 309);

-- --------------------------------------------------------

--
-- Table structure for table `regtb`
--

CREATE TABLE `regtb` (
  `id` bigint(20) NOT NULL auto_increment,
  `Name` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `Email` varchar(250) NOT NULL,
  `Address` varchar(500) NOT NULL,
  `Designation` varchar(250) NOT NULL,
  `StationNo` varchar(250) NOT NULL,
  `UserName` varchar(250) NOT NULL,
  `Password` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `regtb`
--

INSERT INTO `regtb` (`id`, `Name`, `Mobile`, `Email`, `Address`, `Designation`, `StationNo`, `UserName`, `Password`) VALUES
(1, 'sangeeth Kumar', '9486365535', 'sangeeth5535@gmail.com', 'No 16, Samnath Plaza, Madurai Main Road, Melapudhur', 'Inspector', 'K4567', 'san', 'san');
