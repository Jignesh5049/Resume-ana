import React, { useState } from 'react';
import {
  Container,
  Paper,
  TextField,
  Button,
  Typography,
  Box,
  Alert,
  CircularProgress,
  Grid,
} from '@mui/material';
import CloudUploadIcon from '@mui/icons-material/CloudUpload';
import axios from 'axios';

const API_BASE = 'http://localhost:8000/api/v1';

const ResumeUpload = ({ onSuccess, onError }) => {
  const [resumeFile, setResumeFile] = useState(null);
  const [jobDescFile, setJobDescFile] = useState(null);
  const [jobTitle, setJobTitle] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);

  const handleResumeChange = (e) => {
    const file = e.target.files?.[0];
    if (file) {
      // Validate file type
      const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain'];
      if (!validTypes.includes(file.type) && !file.name.endsWith('.pdf') && !file.name.endsWith('.docx') && !file.name.endsWith('.txt')) {
        setError('Invalid resume format. Please upload PDF, DOCX, or TXT.');
        return;
      }
      // Validate file size (50MB)
      if (file.size > 50 * 1024 * 1024) {
        setError('File is too large. Maximum size is 50MB.');
        return;
      }
      setResumeFile(file);
      setError(null);
    }
  };

  const handleJobDescChange = (e) => {
    const file = e.target.files?.[0];
    if (file) {
      setJobDescFile(file);
      setError(null);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!resumeFile || !jobDescFile) {
      setError('Both resume and job description files are required.');
      return;
    }

    setLoading(true);
    setError(null);
    setSuccess(null);

    try {
      const formData = new FormData();
      formData.append('resume', resumeFile);
      formData.append('job_description', jobDescFile);
      if (jobTitle) {
        formData.append('job_title', jobTitle);
      }

      const response = await axios.post(`${API_BASE}/upload`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      setSuccess(`Files uploaded successfully! Analysis ID: ${response.data.analysis_id}`);
      onSuccess(response.data.analysis_id);

      // Reset form
      setResumeFile(null);
      setJobDescFile(null);
      setJobTitle('');
    } catch (err) {
      const errorMessage = err.response?.data?.detail || err.message || 'An error occurred';
      setError(`Upload failed: ${errorMessage}`);
      onError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container maxWidth="md">
      <Paper elevation={3} sx={{ p: 4, borderRadius: 2 }}>
        <Typography variant="h4" component="h1" gutterBottom sx={{ mb: 3, fontWeight: 'bold' }}>
          📄 Resume & Job Description Upload
        </Typography>

        <form onSubmit={handleSubmit}>
          <Grid container spacing={3}>
            {/* Resume Upload */}
            <Grid item xs={12}>
              <Box
                sx={{
                  border: '2px dashed #1976d2',
                  borderRadius: 2,
                  p: 3,
                  textAlign: 'center',
                  cursor: 'pointer',
                  backgroundColor: '#f5f5f5',
                  transition: 'all 0.3s ease',
                  '&:hover': {
                    backgroundColor: '#e3f2fd',
                  },
                }}
              >
                <input
                  type="file"
                  accept=".pdf,.docx,.txt"
                  onChange={handleResumeChange}
                  style={{ display: 'none' }}
                  id="resume-input"
                />
                <label htmlFor="resume-input" style={{ cursor: 'pointer', display: 'block' }}>
                  <CloudUploadIcon sx={{ fontSize: 48, color: '#1976d2', mb: 1 }} />
                  <Typography variant="h6">Upload Your Resume</Typography>
                  <Typography variant="body2" color="textSecondary">
                    PDF, DOCX, or TXT (Max 50MB)
                  </Typography>
                  {resumeFile && (
                    <Typography variant="body2" sx={{ mt: 1, color: '#4caf50', fontWeight: 'bold' }}>
                      ✓ {resumeFile.name}
                    </Typography>
                  )}
                </label>
              </Box>
            </Grid>

            {/* Job Description Upload */}
            <Grid item xs={12}>
              <Box
                sx={{
                  border: '2px dashed #1976d2',
                  borderRadius: 2,
                  p: 3,
                  textAlign: 'center',
                  cursor: 'pointer',
                  backgroundColor: '#f5f5f5',
                  transition: 'all 0.3s ease',
                  '&:hover': {
                    backgroundColor: '#e3f2fd',
                  },
                }}
              >
                <input
                  type="file"
                  accept=".txt,.pdf"
                  onChange={handleJobDescChange}
                  style={{ display: 'none' }}
                  id="jobdesc-input"
                />
                <label htmlFor="jobdesc-input" style={{ cursor: 'pointer', display: 'block' }}>
                  <CloudUploadIcon sx={{ fontSize: 48, color: '#1976d2', mb: 1 }} />
                  <Typography variant="h6">Upload Job Description</Typography>
                  <Typography variant="body2" color="textSecondary">
                    TXT or PDF
                  </Typography>
                  {jobDescFile && (
                    <Typography variant="body2" sx={{ mt: 1, color: '#4caf50', fontWeight: 'bold' }}>
                      ✓ {jobDescFile.name}
                    </Typography>
                  )}
                </label>
              </Box>
            </Grid>

            {/* Job Title (Optional) */}
            <Grid item xs={12}>
              <TextField
                fullWidth
                label="Target Job Title (Optional)"
                placeholder="e.g., Senior Software Engineer"
                value={jobTitle}
                onChange={(e) => setJobTitle(e.target.value)}
                variant="outlined"
              />
            </Grid>

            {/* Error Message */}
            {error && (
              <Grid item xs={12}>
                <Alert severity="error">{error}</Alert>
              </Grid>
            )}

            {/* Success Message */}
            {success && (
              <Grid item xs={12}>
                <Alert severity="success">{success}</Alert>
              </Grid>
            )}

            {/* Submit Button */}
            <Grid item xs={12}>
              <Button
                type="submit"
                variant="contained"
                size="large"
                fullWidth
                disabled={loading || !resumeFile || !jobDescFile}
                sx={{ py: 1.5, fontSize: '1rem' }}
              >
                {loading ? (
                  <>
                    <CircularProgress size={24} sx={{ mr: 1 }} />
                    Uploading...
                  </>
                ) : (
                  'Analyze Resume'
                )}
              </Button>
            </Grid>
          </Grid>
        </form>
      </Paper>
    </Container>
  );
};

export default ResumeUpload;
