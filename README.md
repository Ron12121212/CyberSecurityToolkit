# CyberSecurityToolkit

An interactive Python desktop application developed to explore fundamental cybersecurity concepts through practical implementations, cryptography demonstrations, synthetic data generation, and network security simulations.

The project combines seven educational modules within a unified graphical user interface (GUI), providing an interactive environment for understanding cybersecurity principles and their underlying algorithms.

## Table of Contents

* [Project Overview](#project-overview)
* [Project Objectives](#project-objectives)
* [Features](#features)
* [Technologies and Libraries](#technologies-and-libraries)
* [System Architecture](#system-architecture)
* [Installation](#installation)
* [Usage](#usage)
* [Technical Limitations](#technical-limitations)
* [Future Improvements](#future-improvements)
* [Educational Purpose](#educational-purpose)
* [Authors](#authors)

## Project Overview

CyberSecurityToolkit is an academic cybersecurity project implemented in Python, integrating multiple information security concepts into a single desktop application.

The application provides an interactive environment for exploring cryptographic operations, data integrity, synthetic data generation, HTTP communication, mathematical algorithms, and network behavior.

Each module includes an integrated explanation, configurable input fields, and a shared console that displays execution results and system messages.

The graphical interface was developed using Tkinter, allowing users to interact with the implemented algorithms without requiring command line interaction during normal operation.

## Project Objectives

* Develop practical implementations of fundamental cybersecurity concepts.
* Demonstrate the differences between hashing and symmetric encryption.
* Explore classical cryptographic algorithms.
* Understand mathematical concepts associated with cryptography.
* Investigate HTTP communication and web page structure.
* Demonstrate concurrent programming and network communication.
* Explore synthetic data generation for privacy conscious testing.
* Apply software engineering principles through an interactive graphical application.

## Features

### 1. Synthetic Data Generation | Faker

Generates realistic synthetic personal information using the Faker library.

**Capabilities**

* Random name generation
* Synthetic email addresses
* Synthetic residential addresses
* Multilingual data generation
* International character encoding demonstrations

**Supported Languages**

| Language | Locale |
| :--- | :--- |
| English | en_US |
| Italian | it_IT |
| Hebrew | he_IL |
| Japanese | ja_JP |

**Key Concepts**

Data privacy, synthetic datasets, localization, internationalization, and character encoding.

### 2. HTML Source Analysis | Source Scan

Provides an interface for retrieving HTML source code through HTTP requests and examining its textual structure.

**Capabilities**

* HTTP request handling
* HTML source retrieval
* Keyword searching
* Case insensitive matching
* Character position identification
* Match counting
* Exception handling

The module displays the retrieved source code and the corresponding keyword search results in the integrated console.

**Key Concepts**

HTTP communication, HTML structure, string processing, and web content analysis.

### 3. Hashing and Symmetric Encryption

Demonstrates the fundamental differences between cryptographic hashing and symmetric encryption.

#### SHA-256

Uses Python's `hashlib` library to generate a cryptographic digest of a given input.

**Characteristics**

* Deterministic output
* Fixed digest length of 256 bits
* Data integrity verification
* Sensitivity to input modifications

#### Fernet Encryption

Uses the `cryptography` library to demonstrate authenticated symmetric encryption.

**Characteristics**

* Symmetric key generation
* Data encryption
* Randomized ciphertext
* Message authentication
* Confidentiality and integrity protection

The current interface generates and displays an encryption key alongside the encrypted message for educational purposes.

#### Comparison

| Property | SHA-256 | Fernet |
| :--- | :--- | :--- |
| Operation | Hashing | Symmetric Encryption |
| Reversible | No | Yes, with the corresponding key |
| Requires a Key | No | Yes |
| Deterministic Output | Yes | No |
| Primary Purpose | Data Integrity | Confidentiality and Integrity |
| Python Library | hashlib | cryptography |

**Key Concepts**

Cryptographic hashing, symmetric encryption, confidentiality, integrity, authentication, and key management.

### 4. Caesar Cipher Demonstration

An educational module dedicated to the classical Caesar cipher and its underlying substitution mechanism.

The module illustrates how fixed alphabetic shifts affect textual representation and demonstrates the historical development of cryptographic techniques.

**Key Concepts**

* Classical cryptography
* Substitution ciphers
* Modular arithmetic
* Alphabetic transformations
* Historical encryption methods

### 5. Vigenere Cipher Demonstration

An educational module exploring a variation of classical polyalphabetic encryption.

The implementation demonstrates how character transformations can depend on their position within a message.

The implemented variation uses a changing shift value and differs from the traditional repeating keyword Vigenere cipher.

**Key Concepts**

* Polyalphabetic substitution
* Position dependent transformations
* Classical encryption algorithms
* Mathematical representations of text
* Historical cryptographic methods

### 6. Modular Subset Sum Problem | MSSP

A mathematical module exploring numerical relationships between groups of integers and shared subset sums.

The module demonstrates the application of computational mathematics and discrete mathematical concepts within an educational cybersecurity environment.

The current implementation operates on ordinary integer subset sums despite the modular terminology used in the graphical interface.

**Key Concepts**

* Discrete mathematics
* Combinatorial mathematics
* Set theory
* Recursive programming
* Computational complexity
* Mathematical modeling

### 7. Network Stress Testing Simulation

An educational networking module designed to demonstrate concurrent TCP communication and the relationship between network activity and system availability.

The implementation uses Python threading and socket programming to illustrate concurrent network operations.

**Key Concepts**

* TCP communication
* Socket programming
* Multithreading
* Concurrent execution
* Network availability
* Resource consumption
* Denial of Service awareness

> [!WARNING]
> This module generates real network traffic and is intended exclusively for isolated, authorized laboratory environments. The current implementation does not include a dedicated stop mechanism and may continue running indefinitely. It should never be used against public services or unauthorized systems.

## Technologies and Libraries

### Programming Language

* Python 


### Graphical User Interface

The `CyberToolkitGUI` class is responsible for managing the main application window and coordinating user interaction.

Its responsibilities include:

* Application initialization
* Tab management
* Graphical component creation
* Input handling
* Event management
* Console management
* Result visualization
* Clipboard interaction

### Functional Modules

Each functional module is implemented within a dedicated tab containing its own input components, educational explanations, and execution callbacks.

This organization provides separation between the different educational functionalities while maintaining a consistent user experience.

### Concurrent Execution

The networking component uses Python's threading capabilities to demonstrate concurrent execution.

The `SimulationThread` class represents an individual network worker and separates network operations from the main graphical execution flow.

### Integrated Logging System

The application includes a shared scrolling console that provides centralized execution feedback.

The console supports:

* Informational messages
* Execution results
* Error messages
* Processing status
* Automatic scrolling
* Shared output across modules

### Application Workflow

1. Initialize the graphical application.
2. Load the available educational modules.
3. Select a module through the navigation tabs.
4. Provide the relevant input.
5. Validate the submitted information where implemented.
6. Execute the selected functionality.
7. Display the results in the integrated console.


## Usage

### Example 1. Synthetic Data Generation

1. Open the **Faker** tab.
2. Select a supported language.
3. Click **GENERATE DATA**.
4. Review the generated information in the console.

Example output format:

```text
[INFO] Faker Generated:
NAME: John Smith
EMAIL: john.smith@example.com
ADDR: 123 Example Street
```

The generated information changes between executions.

### Example 2. SHA-256 Hashing

1. Open the **Hashing** tab.
2. Enter the following text.

```text
abc
```

3. Select **SHA-256 (Hash)**.
4. Click **ENCRYPT / HASH DATA**.

Expected output:

```text
[INFO] SHA-256: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

Repeating the operation with the same input produces the same digest.

Modifying even a single character produces a substantially different result.

### Example 3. Symmetric Encryption

1. Open the **Hashing** tab.
2. Enter a sample message.
3. Select **Fernet (Encryption)**.
4. Click **ENCRYPT / HASH DATA**.
5. Observe the generated encryption key and ciphertext.

Each execution generates a new encryption key and encrypted output.

This demonstrates the difference between deterministic hashing and randomized authenticated encryption.


## Input Validation and Error Handling

The application incorporates several validation and exception handling mechanisms to improve usability.

These include:

* Empty input detection
* Numeric input validation
* Alphabetic character validation
* HTTP request timeout handling
* Exception handling
* Parameter format verification
* Console based error reporting

Validation coverage varies between modules.


## Ethical and Responsible Use

This software is intended exclusively for educational and authorized research purposes.

Users are responsible for ensuring that their activities comply with applicable laws, regulations, and authorization requirements.

All network-related experiments must be conducted within controlled environments owned by the user or explicitly authorized for testing.

Do not use the application to disrupt services, access unauthorized resources, compromise information, or interfere with third-party infrastructure.

Use synthetic information when working with the application and avoid entering sensitive personal data, passwords, or confidential information.

## Authors

### Ron Haba

### Matan Sides

ity and computer science disciplines.
