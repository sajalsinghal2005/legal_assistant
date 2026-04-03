require('dotenv').config();
const express = require('express');
const multer = require('multer');
const path = require('path');
const cors = require('cors');
const fs = require('fs');

const { extractText } = require('./ocr');
const { analyzeDocument } = require('./gemini');

const app = express();
const port = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static('public'));

// Multer setup for file uploads
const storage = multer.diskStorage({
    destination: (req, file, cb) => {
        cb(null, 'uploads/');
    },
    filename: (req, file, cb) => {
        cb(null, Date.now() + '-' + file.originalname);
    }
});

const upload = multer({ 
    storage: storage,
    fileFilter: (req, file, cb) => {
        const filetypes = /jpeg|jpg|png|pdf/;
        const extname = filetypes.test(path.extname(file.originalname).toLowerCase());
        const mimetype = filetypes.test(file.mimetype);
        if (mimetype && extname) {
            return cb(null, true);
        } else {
            cb('Error: Only Images and PDFs are allowed!');
        }
    }
});

// Routes
app.post('/analyze', upload.single('file'), async (req, res) => {
    try {
        if (!req.file) {
            return res.status(400).json({ error: 'No file uploaded' });
        }

        const filePath = req.file.path;
        console.log(`Processing file: ${filePath}`);

        // 1. OCR Extraction
        const extractedText = await extractText(filePath);
        console.log('OCR Extraction Complete');

        // 2. AI Analysis
        const analysis = await analyzeDocument(extractedText);
        console.log('AI Analysis Complete');

        // Optional: Clean up uploaded file
        // fs.unlinkSync(filePath);

        res.json({
            extracted_text: extractedText,
            analysis: analysis
        });

    } catch (error) {
        console.error('Error during analysis:', error);
        res.status(500).json({ error: error.message || 'Internal Server Error' });
    }
});

app.listen(port, () => {
    console.log(`LegalEase AI server running at http://localhost:${port}`);
});
