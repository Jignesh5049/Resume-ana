import React, { useState } from 'react';
import { Container, Box, AppBar, Toolbar, Typography, Tabs, Tab, Paper } from '@mui/material';
import { createTheme, ThemeProvider } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import ResumeUpload from './components/ResumeUpload';
import ScoreVisualization from './components/ScoreVisualization';

const theme = createTheme({
  palette: {
    primary: {
      main: '#667eea',
    },
    secondary: {
      main: '#764ba2',
    },
    background: {
      default: '#f5f7fa',
    },
  },
  typography: {
    fontFamily: '"Segoe UI", "Roboto", "Oxygen", "Ubuntu", "Cantarell", sans-serif',
    h1: {
      fontWeight: 700,
    },
    h5: {
      fontWeight: 600,
    },
  },
  shape: {
    borderRadius: 8,
  },
});

const App = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [analysisId, setAnalysisId] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleTabChange = (event, newValue) => {
    setActiveTab(newValue);
  };

  const handleUploadSuccess = (id) => {
    setAnalysisId(id);
    setActiveTab(1);
    setError(null);
  };

  const handleUploadError = (errorMsg) => {
    setError(errorMsg);
  };

  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
        {/* Header */}
        <AppBar position="sticky" sx={{ background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' }}>
          <Toolbar>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
              <Box sx={{ fontSize: 28 }}>📊</Box>
              <Box>
                <Typography variant="h5" component="div" sx={{ fontWeight: 'bold' }}>
                  AI Resume Analyzer
                </Typography>
                <Typography variant="caption" sx={{ opacity: 0.9 }}>
                  Intelligent Job Match Scoring
                </Typography>
              </Box>
            </Box>
          </Toolbar>
        </AppBar>

        {/* Content */}
        <Container maxWidth="xl" sx={{ flex: 1, py: 4 }}>
          <Paper elevation={0} sx={{ borderRadius: 2 }}>
            <Tabs value={activeTab} onChange={handleTabChange} sx={{ borderBottom: 1, borderColor: 'divider' }}>
              <Tab label="📤 Upload" />
              <Tab label="📈 Results" disabled={!analysisId} />
            </Tabs>

            <Box sx={{ py: 3 }}>
              {activeTab === 0 && (
                <ResumeUpload onSuccess={handleUploadSuccess} onError={handleUploadError} />
              )}

              {activeTab === 1 && analysisId && (
                <ScoreVisualization analysisId={analysisId} onLoading={setIsLoading} onError={handleUploadError} />
              )}
            </Box>
          </Paper>
        </Container>

        {/* Footer */}
        <Box component="footer" sx={{ backgroundColor: '#f5f7fa', py: 3, borderTop: 1, borderColor: 'divider', mt: 'auto' }}>
          <Container maxWidth="xl">
            <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <Typography variant="body2" color="textSecondary">
                © 2024 AI Resume Analyzer. All rights reserved.
              </Typography>
              <Typography variant="body2" color="textSecondary">
                Powered by FastAPI & React
              </Typography>
            </Box>
          </Container>
        </Box>
      </Box>
    </ThemeProvider>
  );
};

export default App;
