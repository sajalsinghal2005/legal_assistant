const pdf = require('pdf-parse');
const fs = require('fs');
const path = require('path');

async function testExtraction() {
  const filePath = path.resolve('c:/mnit_hackathon/uploads/1774085185757-Legal_Notice_Test_Document.pdf');
  console.log(`Testing file: ${filePath}`);
  try {
    const dataBuffer = fs.readFileSync(filePath);
    const data = await pdf(dataBuffer);
    console.log('Extracted text length:', data.text.length);
    console.log('Text preview:', data.text.substring(0, 100));
  } catch (error) {
    console.error('Extraction Error:', error);
  }
}

testExtraction();
