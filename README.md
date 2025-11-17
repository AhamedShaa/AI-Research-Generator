# AI Research Generator 🤖📚

An intelligent research report generator powered by AWS Bedrock, Lambda, and Streamlit. This application leverages Meta's Llama 3 70B model to generate comprehensive research reports on any topic and stores them in AWS S3.

## 🌟 Features

- **AI-Powered Research**: Uses Meta Llama 3 70B model via AWS Bedrock for generating detailed research reports
- **Cloud-Based Architecture**: Serverless deployment using AWS Lambda and API Gateway
- **User-Friendly Interface**: Interactive Streamlit web application for easy access
- **PDF Export**: Download generated research reports as PDF files
- **S3 Storage**: Automatic storage of all generated reports in AWS S3 with timestamps
- **RESTful API**: Accessible via API Gateway for integration with other applications

## 🏗️ Architecture

```
┌─────────────────┐
│  Streamlit UI   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  API Gateway    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────┐
│  AWS Lambda     │─────▶│ AWS Bedrock  │
└────────┬────────┘      │ Llama 3 70B  │
         │               └──────────────┘
         ▼
┌─────────────────┐
│    AWS S3       │
│  (Storage)      │
└─────────────────┘
```

## 📋 Prerequisites

- AWS Account with appropriate permissions
- AWS CLI configured
- Python 3.8 or higher
- Git

### Required AWS Services:
- **AWS Bedrock**: Access to Meta Llama 3 70B model
- **AWS Lambda**: Function execution
- **AWS S3**: Storage bucket (`aws-bedrock-project-2`)
- **AWS API Gateway**: REST API endpoint

## 🚀 Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/AhamedShaa/AI-Research-Generator.git
cd AI-Research-Generator
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. AWS Configuration

Configure your AWS credentials:

```bash
aws configure
```

Verify your AWS identity:

```bash
aws sts get-caller-identity
```

### 4. AWS S3 Bucket Setup

Create an S3 bucket for storing research reports:

```bash
aws s3 mb s3://aws-bedrock-project-2 --region us-east-1
```

### 5. AWS Lambda Deployment

1. Create a Lambda function in AWS Console
2. Upload `lambda_function.py` as the function code
3. Set the runtime to Python 3.x
4. Configure environment variables if needed
5. Attach necessary IAM roles with permissions for:
   - AWS Bedrock access
   - S3 write permissions
   - CloudWatch Logs

### 6. API Gateway Setup

1. Create a new REST API in API Gateway
2. Create a POST method pointing to your Lambda function
3. Deploy the API to a stage (e.g., `dev`)
4. Note the API endpoint URL

### 7. Update Streamlit Configuration

Update the `API_URL` in `streamlit.py` with your API Gateway endpoint:

```python
API_URL = "https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/dev/research"
```

## 💻 Usage

### Running the Streamlit Application

```bash
streamlit run streamlit.py
```

The application will open in your default browser. 

### Using the Application

1. Enter a research topic in the text input field
2. Click "Generate Research Report"
3. Wait for the AI to generate the report (typically 10-30 seconds)
4. View the generated research report
5. Download as PDF if needed

### API Usage

You can also call the API directly:

```python
import requests
import json

url = "https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/dev/research"

payload = json.dumps({
    "topic": "AI in Healthcare"
})

headers = {
    'Content-Type': 'application/json'
}

response = requests.post(url, headers=headers, data=payload)
print(response.json())
```

## 📁 Project Structure

```
AI-Research-Generator/
│
├── lambda_function.py      # AWS Lambda handler for research generation
├── streamlit.py            # Streamlit web application
├── request.py              # Sample API request script
├── requirements.txt        # Python dependencies
├── commands.txt            # Useful AWS commands
└── README.md               # Project documentation
```

## 🔧 Configuration

### Lambda Function Configuration

- **Region**: `us-east-1`
- **Model**: `meta.llama3-70b-instruct-v1:0`
- **S3 Bucket**: `aws-bedrock-project-2`
- **Timeout**: 300 seconds
- **Memory**: 512 MB (recommended)

### Model Parameters

- **Max Tokens**: 512
- **Temperature**: 0.5
- **Top P**: 0.95
- **Output Length**: ~100 words

## 🛠️ Technologies Used

- **AWS Bedrock**: AI model hosting and inference
- **AWS Lambda**: Serverless compute
- **AWS S3**: Object storage
- **AWS API Gateway**: REST API management
- **Python**: Primary programming language
- **Streamlit**: Web application framework
- **FPDF**: PDF generation
- **Boto3**: AWS SDK for Python

## 📊 API Response Format

```json
{
  "statusCode": 200,
  "body": {
    "message": "Research report generated and saved to S3 successfully.",
    "s3_bucket": "aws-bedrock-project-2",
    "s3_key": "input/bedrock_response_20251117T120000Z.txt",
    "response": "Generated research report text..."
  }
}
```

## 🔒 Security Considerations

- Ensure IAM roles follow the principle of least privilege
- Keep AWS credentials secure and never commit them to version control
- Use environment variables for sensitive configuration
- Enable CloudWatch logging for monitoring
- Implement API throttling and usage limits

## 🐛 Troubleshooting

### Common Issues

1. **Bedrock Access Denied**: Ensure your AWS account has access to Bedrock and the Llama 3 model
2. **S3 Permission Issues**: Verify Lambda execution role has S3 write permissions
3. **Timeout Errors**: Increase Lambda timeout setting if needed
4. **API Gateway 502 Error**: Check Lambda function logs in CloudWatch

## 📝 License

This project is open source and available for educational and personal use.

## 👤 Author

**Ahamed Shaa**

- GitHub: [@AhamedShaa](https://github.com/AhamedShaa)

## 🙏 Acknowledgments

- AWS Documentation and Examples
- Meta AI for the Llama 3 model
- Streamlit community

## 📮 Contact & Support

For issues, questions, or contributions, please open an issue on GitHub.

---

**Happy Researching! 🚀**
