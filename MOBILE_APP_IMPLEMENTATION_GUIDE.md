# UCPS Mobile Application - Complete Implementation Guide

## 📱 Universal Cloud Print System - Mobile App Developer Handbook

**Version:** 2.0  
**Last Updated:** August 2026  
**Target Platforms:** iOS, Android, React Native, Flutter, Native  
**API Base URL:** `https://print.codingverse.me/`

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [System Architecture](#system-architecture)
3. [API Reference](#api-reference)
4. [Authentication Flow](#authentication-flow)
5. [Core Features Implementation](#core-features-implementation)
6. [React Native Implementation](#react-native-implementation)
7. [Flutter Implementation](#flutter-implementation)
8. [Native Android Implementation](#native-android-implementation)
9. [Error Handling & Troubleshooting](#error-handling--troubleshooting)
10. [Security Best Practices](#security-best-practices)
11. [Testing Guide](#testing-guide)

---

## Introduction

UCPS (Universal Cloud Print System) is a cloud-based printing solution designed for university campuses and print shops. The system supports:

- **Student Portal**: Upload, print, and manage documents
- **Operator Dashboard**: Manage print queues and billing
- **Guest Mode**: Quick print without registration
- **Cloud Drive**: Persistent document storage
- **Multiple Payment Methods**: bKash and Cash

### Key Features for Mobile Apps:
✅ QR Code-based printer pairing  
✅ Real-time print job tracking  
✅ Cloud document management  
✅ Multiple file formats support (PDF, PNG, JPG)  
✅ Secure file encryption  
✅ Role-based access control  

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Mobile Application                       │
│  (React Native / Flutter / Native Android/iOS)              │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       │ HTTPS Requests
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              API Gateway (PHP Backend)                      │
│  https://print.codingverse.me/                              │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
    ┌────────┐   ┌──────────┐   ┌──────────┐
    │ SQLite │   │ File     │   │ System   │
    │ DB     │   │ Storage  │   │ Logs     │
    └────────┘   └──────────┘   └──────────┘
```

---

## API Reference

### 1. Authentication API

#### Login Endpoint
```
POST /login.php
```

**Request Body (Form-Data):**
```json
{
  "email": "student1@ewu.edu.bd",
  "password": "password123",
  "role": "student"
}
```

**Response Success (200):**
```json
{
  "status": "success",
  "message": "Login successful",
  "user": {
    "id": 1,
    "username": "student1",
    "email": "student1@ewu.edu.bd",
    "role": "student",
    "name": "Wahidur Rahman",
    "studentId": "2022-1-60-001",
    "dept": "CSE",
    "avatar": null,
    "node_id": null
  }
}
```

**Response Error (401):**
```json
{
  "status": "error",
  "message": "Invalid email or password."
}
```

**Test Credentials:**
```
Student 1:
  Email: student1@ewu.edu.bd
  Password: password123
  Role: student

Student 2:
  Email: student2@ewu.edu.bd
  Password: password123
  Role: student

Operator:
  Email: operator@ewu.edu.bd
  Password: password123
  Role: operator
```

---

#### Registration Endpoint
```
POST /register.php
```

**Request Body (Form-Data):**
```json
{
  "role": "student",
  "name": "John Doe",
  "email": "john@ewu.edu.bd",
  "password": "secure_password",
  "student_id": "2023-1-60-050",
  "dept": "CSE"
}
```

**Response Success (200):**
```json
{
  "status": "success",
  "message": "Registration successful! You can now log in."
}
```

---

### 2. Printing API

#### Submit Print Job
```
POST /upload.php
```

**Request Body (Form-Data - Multipart):**
```
- print_file: <file> [required]
  Format: PDF, PNG, JPG
  Max Size: 10MB
  
- printer_id: "PRN001" [required]
  Options: PRN001, PRN002
  
- user_id: 1 [required]
  Use "guest" for guest mode
  
- payment_method: "Cash" or "bKash" [required]

- page_size: "A4" [optional, default: "A4"]
  Options: A4, A3, Letter

- page_range: "all" [optional, default: "all"]
  Examples: "1-5", "1,3,5", "all"

- copies: 1 [optional, default: 1]
  Range: 1-999

- print_color: "monochrome" [optional, default: "monochrome"]
  Options: "monochrome", "color"
```

**Response Success (200):**
```json
{
  "status": "success",
  "message": "Job submitted to database queue successfully",
  "data": {
    "job_id": "UCPS-1001",
    "secure_name": "20260818_a1b2c3d4e5f6g7h8.pdf",
    "printer": "HP LaserJet Pro 400"
  }
}
```

**Pricing:**
- Monochrome: 5 BDT/page
- Color: 15 BDT/page

---

#### Upload to Cloud Drive
```
POST /upload_to_drive.php
```

**Request Body (Form-Data - Multipart):**
```
- user_id: 1 [required]
- print_file: <file> [required]
  Format: PDF, PNG, JPG
  Max Size: 10MB
```

**Response Success (200):**
```json
{
  "status": "success",
  "message": "File uploaded to drive successfully.",
  "data": {
    "doc_id": 5,
    "filename": "document.pdf",
    "secure_name": "20260818_a1b2c3d4e5f6g7h8.pdf"
  }
}
```

---

#### View Document (Inline)
```
GET /view_file.php?doc_id=5&user_id=1
```

**Response:** File stream with appropriate MIME type  
**Note:** Browser will render PDF/images inline, not download

---

#### Get Document as Base64
```
GET /view_file_base64.php?doc_id=5&user_id=1
```

**Response Success (200):**
```json
{
  "status": "success",
  "filename": "document.pdf",
  "format": "PDF",
  "pdf_base64": "JVBERi0xLjQKJeLjz9MNCjEgMCBvYmoK..."
}
```

---

### 3. Job Management API

#### Cancel Print Job
```
POST /delete_job.php
```

**Request Body (Form-Data):**
```
- job_uuid: "UCPS-1001" [required]
  OR
- job_id: 1001 [required]

- user_id: 1 [optional]
  OR
- operator_id: 4 [optional]
```

**Authorization Rules:**
- Operators can delete any job
- Students can only delete their own jobs

**Response Success (200):**
```json
{
  "status": "success",
  "message": "Job and spooler files successfully deleted."
}
```

**Response Error (403):**
```json
{
  "status": "error",
  "message": "Forbidden. Access denied to cancel this print job."
}
```

---

#### Process Payment
```
POST /process_payment.php
```

**Request Body (Form-Data):**
```
- job_id: "UCPS-1001" [required]

- action: "ApproveCash" or "bKash" [required]

- operator_id: 4 [required]
```

**Payment Status Values:**
- `Unpaid` - Awaiting cash payment
- `Cash_Approved` - Approved by operator
- `bKash_Paid` - Paid via bKash

**Response Success (200):**
```json
{
  "status": "success",
  "message": "Payment transaction settled successfully",
  "payment_status": "Cash_Approved"
}
```

---

#### Update Job Status (Spooler Callback)
```
POST /update_status.php
```

**Request Body (Form-Data):**
```
- job_id: "UCPS-1001" [required]

- printer_id: "PRN001" [required]

- status: "Completed" or "Failed" [required]
```

**Response Success (200):**
```json
{
  "status": "success",
  "message": "Job state updated and printer released.",
  "cleanup": "Secure file erased from spooler buffer"
}
```

---

## Authentication Flow

### Student Login Flow

```
┌─────────────────┐
│  Launch App     │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────┐
│ Check Local Storage/Cache   │
│ (User session stored?)      │
└────────┬────────────────────┘
         │
    ┌────┴────┐
    │          │
   YES        NO
    │          │
    ▼          ▼
  Resume    Show Login
  Session   Screen
    │          │
    └────┬─────┘
         │
         ▼
┌──────────────────────────────┐
│ POST /login.php              │
│ {email, password, role}      │
└────────┬─────────────────────┘
         │
    ┌────┴────┐
    │          │
 Success    Error
    │          │
    ▼          ▼
  Save User  Show Error
  Session    Message
    │
    ▼
  Load Dashboard
```

### Guest Print Flow

```
┌──────────────────┐
│ "Print as Guest" │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────┐
│ Scan Printer QR Code     │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Select File              │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Choose Payment Method    │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│ POST /upload.php         │
│ user_id = "guest"        │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Show Receipt + Job ID    │
└──────────────────────────┘
```

---

## Core Features Implementation

### Feature 1: File Upload & Printing

**User Flow:**
1. Select/capture file from device
2. Validate file format and size
3. Choose printer from available list
4. Configure print settings
5. Choose payment method
6. Submit to API
7. Receive job ID and receipt

**Validation Rules:**
- Allowed formats: PDF, PNG, JPG
- Maximum file size: 10MB
- Minimum 1 copy, Maximum 999 copies
- Page range format: "1-5", "1,3,5", or "all"

---

### Feature 2: Cloud Drive Management

**CRUD Operations:**

**Create (Upload):**
```
POST /upload_to_drive.php
```

**Read (List):**
```
GET /get_documents.php?user_id=1
```

**Update (Rename):**
```
POST /rename_document.php
{
  "doc_id": 5,
  "user_id": 1,
  "new_name": "My Document.pdf"
}
```

**Delete:**
```
POST /delete_document.php
{
  "doc_id": 5,
  "user_id": 1
}
```

---

### Feature 3: Print Job Tracking

**Real-time Status Updates:**
```
Job Status Flow:
Pending → Printing → Completed
       ↓              ↓
       └─→ Failed ←──┘
```

**Poll Status Every 3-5 seconds:**
```javascript
// Pseudo-code
setInterval(async () => {
  const jobs = await fetchUserPrintJobs(userId);
  updateUI(jobs);
}, 3000);
```

---

### Feature 4: QR Code Pairing

**Implementation:**
1. Scan QR code from printer label
2. Extract printer ID from URL parameter
3. Validate printer availability
4. Store active printer in session
5. Enable print controls

**QR Code Format:**
```
https://print.codingverse.me/?printer_id=PRN001
```

---

## React Native Implementation

### Project Setup

```bash
# Create new React Native project
npx react-native init UCPSPrinter

# Install required dependencies
npm install axios react-navigation react-native-gesture-handler
npm install react-native-paper react-native-file-viewer
npm install react-native-camera react-native-document-picker
npm install @react-native-async-storage/async-storage

# Install permissions (iOS/Android)
npm install react-native-permissions

cd ios && pod install && cd ..
```

---

### Project Structure

```
UCPSPrinter/
├── src/
│   ├── api/
│   │   ├── config.js
│   │   ├── auth.js
│   │   ├── printing.js
│   │   └── drive.js
│   ├── screens/
│   │   ├── LoginScreen.js
│   │   ├── DashboardScreen.js
│   │   ├── PrintScreen.js
│   │   ├── DriveScreen.js
│   │   └── OperatorScreen.js
│   ├── components/
│   │   ├── FileUpload.js
│   │   ├── PrinterList.js
│   │   ├── JobTracker.js
│   │   └── PaymentModal.js
│   ├── services/
│   │   ├── storage.js
│   │   └── notification.js
│   ├── utils/
│   │   ├── validation.js
│   │   └── constants.js
│   └── App.js
├── app.json
└── package.json
```

---

### API Configuration (React Native)

**File: src/api/config.js**
```javascript
import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const API_BASE_URL = 'https://print.codingverse.me/';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/x-www-form-urlencoded',
  },
});

// Add request interceptor for token attachment
api.interceptors.request.use(
  async (config) => {
    const token = await AsyncStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Add response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      // Token expired, logout user
      await AsyncStorage.removeItem('authToken');
      await AsyncStorage.removeItem('user');
      // Redirect to login
    }
    return Promise.reject(error);
  }
);

export default api;
```

---

### Authentication Module (React Native)

**File: src/api/auth.js**
```javascript
import api from './config';
import AsyncStorage from '@react-native-async-storage/async-storage';

export const authAPI = {
  // Student Login
  login: async (email, password, role = 'student') => {
    try {
      const formData = new FormData();
      formData.append('email', email);
      formData.append('password', password);
      formData.append('role', role);

      const response = await api.post('login.php', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });

      if (response.data.status === 'success') {
        // Save user session
        await AsyncStorage.setItem('user', JSON.stringify(response.data.user));
        await AsyncStorage.setItem('authToken', response.data.user.id.toString());
      }

      return response.data;
    } catch (error) {
      console.error('Login error:', error);
      throw error;
    }
  },

  // Student Registration
  register: async (name, email, password, studentId, dept) => {
    try {
      const formData = new FormData();
      formData.append('role', 'student');
      formData.append('name', name);
      formData.append('email', email);
      formData.append('password', password);
      formData.append('student_id', studentId);
      formData.append('dept', dept);

      const response = await api.post('register.php', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });

      return response.data;
    } catch (error) {
      console.error('Registration error:', error);
      throw error;
    }
  },

  // Get stored user
  getUser: async () => {
    const user = await AsyncStorage.getItem('user');
    return user ? JSON.parse(user) : null;
  },

  // Logout
  logout: async () => {
    await AsyncStorage.removeItem('user');
    await AsyncStorage.removeItem('authToken');
  },
};
```

---

### Printing Module (React Native)

**File: src/api/printing.js**
```javascript
import api from './config';

export const printingAPI = {
  // Submit print job
  submitPrintJob: async (fileUri, fileName, printerId, userId, options = {}) => {
    try {
      const formData = new FormData();
      
      formData.append('print_file', {
        uri: fileUri,
        type: 'application/octet-stream',
        name: fileName,
      });
      
      formData.append('printer_id', printerId);
      formData.append('user_id', userId);
      formData.append('payment_method', options.paymentMethod || 'Cash');
      formData.append('page_size', options.pageSize || 'A4');
      formData.append('page_range', options.pageRange || 'all');
      formData.append('copies', options.copies || 1);
      formData.append('print_color', options.printColor || 'monochrome');

      const response = await api.post('upload.php', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });

      return response.data;
    } catch (error) {
      console.error('Print job submission error:', error);
      throw error;
    }
  },

  // Save to cloud drive
  saveToCloudDrive: async (fileUri, fileName, userId) => {
    try {
      const formData = new FormData();
      
      formData.append('print_file', {
        uri: fileUri,
        type: 'application/octet-stream',
        name: fileName,
      });
      
      formData.append('user_id', userId);

      const response = await api.post('upload_to_drive.php', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });

      return response.data;
    } catch (error) {
      console.error('Cloud drive upload error:', error);
      throw error;
    }
  },

  // Cancel print job
  cancelPrintJob: async (jobUuid, userId) => {
    try {
      const formData = new FormData();
      formData.append('job_uuid', jobUuid);
      formData.append('user_id', userId);

      const response = await api.post('delete_job.php', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });

      return response.data;
    } catch (error) {
      console.error('Job cancellation error:', error);
      throw error;
    }
  },

  // Get document as base64
  getDocumentBase64: async (docId, userId) => {
    try {
      const response = await api.get(
        `view_file_base64.php?doc_id=${docId}&user_id=${userId}`
      );
      return response.data;
    } catch (error) {
      console.error('Document fetch error:', error);
      throw error;
    }
  },
};
```

---

### Login Screen (React Native)

**File: src/screens/LoginScreen.js**
```javascript
import React, { useState } from 'react';
import {
  View,
  Text,
  TextInput,
  TouchableOpacity,
  Alert,
  StyleSheet,
  ActivityIndicator,
} from 'react-native';
import { authAPI } from '../api/auth';

export const LoginScreen = ({ navigation }) => {
  const [email, setEmail] = useState('student1@ewu.edu.bd');
  const [password, setPassword] = useState('password123');
  const [loading, setLoading] = useState(false);
  const [role, setRole] = useState('student');

  const handleLogin = async () => {
    if (!email.trim() || !password.trim()) {
      Alert.alert('Error', 'Please enter email and password');
      return;
    }

    setLoading(true);
    try {
      const result = await authAPI.login(email, password, role);

      if (result.status === 'success') {
        Alert.alert('Success', `Welcome, ${result.user.name}!`);
        navigation.replace(role === 'student' ? 'StudentDashboard' : 'OperatorDashboard');
      } else {
        Alert.alert('Login Failed', result.message);
      }
    } catch (error) {
      Alert.alert('Error', 'Failed to connect to server');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>UCPS - Cloud Print System</Text>

      <View style={styles.roleButtons}>
        <TouchableOpacity
          style={[
            styles.roleButton,
            role === 'student' && styles.roleButtonActive,
          ]}
          onPress={() => setRole('student')}
        >
          <Text style={styles.roleButtonText}>Student</Text>
        </TouchableOpacity>
        <TouchableOpacity
          style={[
            styles.roleButton,
            role === 'operator' && styles.roleButtonActive,
          ]}
          onPress={() => setRole('operator')}
        >
          <Text style={styles.roleButtonText}>Operator</Text>
        </TouchableOpacity>
      </View>

      <TextInput
        placeholder="Email"
        value={email}
        onChangeText={setEmail}
        editable={!loading}
        style={styles.input}
      />

      <TextInput
        placeholder="Password"
        secureTextEntry
        value={password}
        onChangeText={setPassword}
        editable={!loading}
        style={styles.input}
      />

      <TouchableOpacity
        style={[styles.button, loading && styles.buttonDisabled]}
        onPress={handleLogin}
        disabled={loading}
      >
        {loading ? (
          <ActivityIndicator size="small" color="#fff" />
        ) : (
          <Text style={styles.buttonText}>Login</Text>
        )}
      </TouchableOpacity>

      <TouchableOpacity onPress={() => navigation.navigate('Register')}>
        <Text style={styles.registerText}>Don't have an account? Register</Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 20,
    justifyContent: 'center',
    backgroundColor: '#f5f5f5',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 30,
    textAlign: 'center',
  },
  roleButtons: {
    flexDirection: 'row',
    marginBottom: 20,
    gap: 10,
  },
  roleButton: {
    flex: 1,
    padding: 12,
    borderRadius: 8,
    backgroundColor: '#e0e0e0',
    alignItems: 'center',
  },
  roleButtonActive: {
    backgroundColor: '#0ea5e9',
  },
  roleButtonText: {
    fontWeight: '600',
    color: '#333',
  },
  input: {
    borderWidth: 1,
    borderColor: '#ddd',
    padding: 12,
    marginBottom: 15,
    borderRadius: 8,
    backgroundColor: '#fff',
  },
  button: {
    backgroundColor: '#0ea5e9',
    padding: 15,
    borderRadius: 8,
    alignItems: 'center',
    marginBottom: 15,
  },
  buttonDisabled: {
    opacity: 0.6,
  },
  buttonText: {
    color: '#fff',
    fontWeight: '600',
    fontSize: 16,
  },
  registerText: {
    color: '#0ea5e9',
    textAlign: 'center',
    textDecorationLine: 'underline',
  },
});
```

---

### Print Screen (React Native)

**File: src/screens/PrintScreen.js**
```javascript
import React, { useState } from 'react';
import {
  View,
  Text,
  Button,
  TextInput,
  ScrollView,
  StyleSheet,
  ActivityIndicator,
  Alert,
  Picker,
} from 'react-native';
import DocumentPicker from 'react-native-document-picker';
import { printingAPI } from '../api/printing';
import { authAPI } from '../api/auth';

export const PrintScreen = () => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [printerId, setPrinterId] = useState('PRN001');
  const [copies, setCopies] = useState('1');
  const [color, setColor] = useState('monochrome');
  const [paymentMethod, setPaymentMethod] = useState('Cash');
  const [loading, setLoading] = useState(false);
  const [user, setUser] = useState(null);

  React.useEffect(() => {
    const getUser = async () => {
      const currentUser = await authAPI.getUser();
      setUser(currentUser);
    };
    getUser();
  }, []);

  const handleSelectFile = async () => {
    try {
      const result = await DocumentPicker.pick({
        type: [
          DocumentPicker.types.pdf,
          DocumentPicker.types.images,
        ],
      });

      // Check file size (10MB max)
      if (result.size > 10 * 1024 * 1024) {
        Alert.alert('Error', 'File size must be less than 10MB');
        return;
      }

      setSelectedFile(result);
      Alert.alert('Success', `Selected: ${result.name}`);
    } catch (err) {
      if (DocumentPicker.isCancel(err)) {
        // User cancelled
      } else {
        Alert.alert('Error', 'Failed to pick file');
      }
    }
  };

  const handleSubmitPrint = async () => {
    if (!selectedFile || !user) {
      Alert.alert('Error', 'Please select a file and ensure you\'re logged in');
      return;
    }

    setLoading(true);
    try {
      const result = await printingAPI.submitPrintJob(
        selectedFile.uri,
        selectedFile.name,
        printerId,
        user.id,
        {
          paymentMethod,
          copies: parseInt(copies),
          printColor: color,
        }
      );

      if (result.status === 'success') {
        Alert.alert(
          'Success',
          `Job submitted!\nJob ID: ${result.data.job_id}\nCost: ${result.data.cost || 'TBD'} BDT`
        );
        setSelectedFile(null);
      } else {
        Alert.alert('Error', result.message);
      }
    } catch (error) {
      Alert.alert('Error', 'Failed to submit print job');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <ScrollView style={styles.container}>
      <Text style={styles.title}>Submit Print Job</Text>

      <View style={styles.section}>
        <Text style={styles.label}>Selected File:</Text>
        <Text style={styles.value}>
          {selectedFile ? selectedFile.name : 'No file selected'}
        </Text>
        <Button
          title={selectedFile ? 'Change File' : 'Select File'}
          onPress={handleSelectFile}
          disabled={loading}
        />
      </View>

      <View style={styles.section}>
        <Text style={styles.label}>Printer ID:</Text>
        <Picker
          selectedValue={printerId}
          onValueChange={setPrinterId}
          enabled={!loading}
        >
          <Picker.Item label="PRN001 - Lab 3" value="PRN001" />
          <Picker.Item label="PRN002 - Office" value="PRN002" />
        </Picker>
      </View>

      <View style={styles.section}>
        <Text style={styles.label}>Number of Copies:</Text>
        <TextInput
          value={copies}
          onChangeText={setCopies}
          keyboardType="number-pad"
          editable={!loading}
          style={styles.input}
        />
      </View>

      <View style={styles.section}>
        <Text style={styles.label}>Print Color:</Text>
        <Picker
          selectedValue={color}
          onValueChange={setColor}
          enabled={!loading}
        >
          <Picker.Item label="Monochrome (5 BDT/page)" value="monochrome" />
          <Picker.Item label="Color (15 BDT/page)" value="color" />
        </Picker>
      </View>

      <View style={styles.section}>
        <Text style={styles.label}>Payment Method:</Text>
        <Picker
          selectedValue={paymentMethod}
          onValueChange={setPaymentMethod}
          enabled={!loading}
        >
          <Picker.Item label="Cash at Counter" value="Cash" />
          <Picker.Item label="bKash" value="bKash" />
        </Picker>
      </View>

      <View style={styles.section}>
        {loading ? (
          <ActivityIndicator size="large" color="#0ea5e9" />
        ) : (
          <Button
            title="Submit Print Job"
            onPress={handleSubmitPrint}
            disabled={!selectedFile}
            color="#0ea5e9"
          />
        )}
      </View>
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    padding: 15,
    backgroundColor: '#f5f5f5',
  },
  title: {
    fontSize: 22,
    fontWeight: 'bold',
    marginBottom: 20,
  },
  section: {
    backgroundColor: '#fff',
    padding: 15,
    marginBottom: 15,
    borderRadius: 8,
  },
  label: {
    fontWeight: '600',
    marginBottom: 8,
  },
  value: {
    marginBottom: 10,
    color: '#666',
  },
  input: {
    borderWidth: 1,
    borderColor: '#ddd',
    padding: 10,
    borderRadius: 4,
  },
});
```

---

## Flutter Implementation

### Project Setup

```bash
# Create Flutter project
flutter create ucps_printer

# Add dependencies to pubspec.yaml
dependencies:
  flutter:
    sdk: flutter
  http: ^1.1.0
  provider: ^6.0.0
  file_picker: ^5.0.0
  qr_code_scanner: ^1.0.0
  shared_preferences: ^2.0.0
  intl: ^0.18.0
  cached_network_image: ^3.0.0
```

---

### API Service (Flutter)

**File: lib/services/api_service.dart**
```dart
import 'package:http/http.dart' as http;
import 'dart:convert';
import 'package:shared_preferences/shared_preferences.dart';

class ApiService {
  static const String baseUrl = 'https://print.codingverse.me/';
  static String? token;
  static Map<String, dynamic>? currentUser;

  // Login
  static Future<Map<String, dynamic>> login(
    String email,
    String password,
    String role,
  ) async {
    try {
      final request = http.MultipartRequest(
        'POST',
        Uri.parse('${baseUrl}login.php'),
      );

      request.fields['email'] = email;
      request.fields['password'] = password;
      request.fields['role'] = role;

      final response = await request.send();
      final responseBody = await response.stream.bytesToString();
      final data = jsonDecode(responseBody);

      if (data['status'] == 'success') {
        token = data['user']['id'].toString();
        currentUser = data['user'];

        final prefs = await SharedPreferences.getInstance();
        await prefs.setString('token', token!);
        await prefs.setString('user', jsonEncode(currentUser));
      }

      return data;
    } catch (e) {
      return {'status': 'error', 'message': e.toString()};
    }
  }

  // Submit print job
  static Future<Map<String, dynamic>> submitPrintJob(
    String filePath,
    String printerId,
    int userId,
    Map<String, dynamic> options,
  ) async {
    try {
      final request = http.MultipartRequest(
        'POST',
        Uri.parse('${baseUrl}upload.php'),
      );

      request.files.add(await http.MultipartFile.fromPath('print_file', filePath));
      request.fields['printer_id'] = printerId;
      request.fields['user_id'] = userId.toString();
      request.fields['payment_method'] = options['paymentMethod'] ?? 'Cash';
      request.fields['page_size'] = options['pageSize'] ?? 'A4';
      request.fields['copies'] = options['copies']?.toString() ?? '1';
      request.fields['print_color'] = options['printColor'] ?? 'monochrome';

      final response = await request.send();
      final responseBody = await response.stream.bytesToString();
      return jsonDecode(responseBody);
    } catch (e) {
      return {'status': 'error', 'message': e.toString()};
    }
  }

  // Logout
  static Future<void> logout() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('token');
    await prefs.remove('user');
    token = null;
    currentUser = null;
  }
}
```

---

## Error Handling & Troubleshooting

### Common Error Codes

| Code | Error | Solution |
|------|-------|----------|
| 400 | Missing Parameters | Ensure all required fields are sent |
| 401 | Unauthorized | Check credentials or token expiry |
| 403 | Forbidden | Verify permissions for the resource |
| 404 | Not Found | Check if resource ID is correct |
| 409 | Conflict | Email already exists (registration) |
| 413 | File Too Large | File exceeds 10MB limit |
| 415 | Unsupported Format | Use PDF, PNG, or JPG files |
| 500 | Server Error | Contact support or try again later |

---

### Network Error Handling

```javascript
// React Native Example
const handleNetworkError = (error) => {
  if (!error.response) {
    // Network error
    Alert.alert('Network Error', 'Please check your internet connection');
  } else if (error.response.status === 401) {
    // Unauthorized
    authAPI.logout();
    navigation.replace('Login');
  } else if (error.response.status >= 500) {
    // Server error
    Alert.alert('Server Error', 'Please try again later');
  } else {
    // Other errors
    Alert.alert('Error', error.response.data?.message || 'An error occurred');
  }
};
```

---

### Common Issues & Solutions

**Issue 1: CORS Error**
```
Error: No 'Access-Control-Allow-Origin' header
```
Solution: Ensure your server has proper CORS headers configured in `cors.php`

**Issue 2: File Upload Fails**
```
Error: File size exceeds limit
```
Solution: Compress file or split into smaller chunks (max 10MB)

**Issue 3: Authentication Token Expires**
```
Error: 401 Unauthorized after 24 hours
```
Solution: Implement token refresh mechanism or re-login

---

## Security Best Practices

### 1. Store Credentials Securely

```javascript
// ❌ DON'T: Store plaintext passwords
localStorage.setItem('password', password);

// ✅ DO: Use secure storage
import * as SecureStore from 'expo-secure-store';
await SecureStore.setItemAsync('authToken', token);
```

### 2. Use HTTPS Only

```javascript
const BASE_URL = 'https://print.codingverse.me/'; // ✅ Secure
const BASE_URL = 'http://print.codingverse.me/';  // ❌ Insecure
```

### 3. Validate Input

```javascript
// ✅ DO: Validate file type and size
const validateFile = (file) => {
  const allowedTypes = ['application/pdf', 'image/png', 'image/jpeg'];
  const maxSize = 10 * 1024 * 1024; // 10MB
  
  if (!allowedTypes.includes(file.type)) {
    throw new Error('Invalid file type');
  }
  if (file.size > maxSize) {
    throw new Error('File too large');
  }
  return true;
};
```

### 4. Implement Rate Limiting

```javascript
// Prevent brute force attacks
const loginAttempts = {};

const checkRateLimit = (email) => {
  const attempts = loginAttempts[email] || 0;
  if (attempts > 5) {
    throw new Error('Too many login attempts. Try again later.');
  }
  loginAttempts[email] = attempts + 1;
  
  setTimeout(() => {
    loginAttempts[email] = 0;
  }, 15 * 60 * 1000); // 15 minutes
};
```

---

## Testing Guide

### Unit Testing (Jest + React Native Testing Library)

```javascript
import { authAPI } from '../api/auth';
import * as AsyncStorage from '@react-native-async-storage/async-storage';

jest.mock('@react-native-async-storage/async-storage');

describe('Authentication', () => {
  test('Login with valid credentials', async () => {
    // Mock API response
    global.fetch = jest.fn(() =>
      Promise.resolve({
        json: () => Promise.resolve({
          status: 'success',
          user: { id: 1, email: 'test@ewu.edu.bd' }
        })
      })
    );

    const result = await authAPI.login('test@ewu.edu.bd', 'password', 'student');
    
    expect(result.status).toBe('success');
    expect(AsyncStorage.setItem).toHaveBeenCalledWith('user', expect.any(String));
  });

  test('Login with invalid credentials', async () => {
    global.fetch = jest.fn(() =>
      Promise.resolve({
        json: () => Promise.resolve({
          status: 'error',
          message: 'Invalid email or password'
        })
      })
    );

    const result = await authAPI.login('test@ewu.edu.bd', 'wrong', 'student');
    
    expect(result.status).toBe('error');
  });
});
```

---

### Integration Testing

```javascript
describe('Print Job Workflow', () => {
  let userId;

  beforeAll(async () => {
    // Login first
    const loginResult = await authAPI.login(
      'student1@ewu.edu.bd',
      'password123',
      'student'
    );
    userId = loginResult.user.id;
  });

  test('Complete print workflow', async () => {
    // 1. Upload file
    const uploadResult = await printingAPI.submitPrintJob(
      '/path/to/file.pdf',
      'PRN001',
      userId,
      { paymentMethod: 'Cash' }
    );

    expect(uploadResult.status).toBe('success');
    const jobId = uploadResult.data.job_id;

    // 2. Cancel job
    const cancelResult = await printingAPI.cancelPrintJob(jobId, userId);
    expect(cancelResult.status).toBe('success');
  });
});
```

---

### Manual Testing Checklist

- [ ] Login with student credentials
- [ ] Login with operator credentials
- [ ] Register new student account
- [ ] Upload PDF file (< 10MB)
- [ ] Upload PNG/JPG image
- [ ] Try upload > 10MB (should fail)
- [ ] Select printer from list
- [ ] Configure print settings
- [ ] Choose payment method
- [ ] Submit print job
- [ ] View receipt
- [ ] Cancel pending job
- [ ] Upload to cloud drive
- [ ] View document from drive
- [ ] Download as Base64
- [ ] Scan QR code for printer pairing
- [ ] Test offline mode
- [ ] Check error messages
- [ ] Logout and login again

---

## Deployment Checklist

**Before Production Release:**

- [ ] Update API_BASE_URL to production domain
- [ ] Remove debug logging
- [ ] Implement error tracking (Sentry, Crashlytics)
- [ ] Add analytics (Google Analytics, Mixpanel)
- [ ] Set up HTTPS/SSL certificate
- [ ] Test on multiple devices
- [ ] Performance testing (Lighthouse, Android Profiler)
- [ ] Security audit
- [ ] Privacy policy review
- [ ] Terms & conditions setup
- [ ] Create app store listings
- [ ] Set up CI/CD pipeline

---

## Support & Contact

**For API Support:**
- Email: support@print.codingverse.me
- Documentation: https://print.codingverse.me/docs
- GitHub Issues: https://github.com/wahidfarhan/UniversalPrinter/issues

**Live Server:**
- Production URL: https://print.codingverse.me/
- Test Credentials: See Authentication section

---

## Appendix: Complete cURL Examples

```bash
# 1. Login
curl -X POST https://print.codingverse.me/login.php \
  -d "email=student1@ewu.edu.bd&password=password123&role=student"

# 2. Register
curl -X POST https://print.codingverse.me/register.php \
  -d "role=student&name=John&email=john@ewu.edu.bd&password=pass&student_id=123&dept=CSE"

# 3. Upload Print Job
curl -X POST https://print.codingverse.me/upload.php \
  -F "print_file=@document.pdf" \
  -F "printer_id=PRN001" \
  -F "user_id=1" \
  -F "payment_method=Cash"

# 4. Save to Drive
curl -X POST https://print.codingverse.me/upload_to_drive.php \
  -F "print_file=@document.pdf" \
  -F "user_id=1"

# 5. View Document
curl "https://print.codingverse.me/view_file.php?doc_id=5&user_id=1" \
  -o document.pdf

# 6. Get Base64
curl "https://print.codingverse.me/view_file_base64.php?doc_id=5&user_id=1"

# 7. Cancel Job
curl -X POST https://print.codingverse.me/delete_job.php \
  -d "job_uuid=UCPS-1001&user_id=1"

# 8. Process Payment
curl -X POST https://print.codingverse.me/process_payment.php \
  -d "job_id=UCPS-1001&operator_id=4&action=ApproveCash"
```

---

**Document Version:** 2.0  
**Last Updated:** August 2026  
**Author:** Wahid Farhan  
**Repository:** https://github.com/wahidfarhan/UniversalPrinter
