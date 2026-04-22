import React, { useEffect, useState } from 'react';
import {
  Container,
  Paper,
  Typography,
  Box,
  Grid,
  Card,
  CardContent,
  LinearProgress,
  Chip,
  CircularProgress,
  Alert,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  Button,
} from '@mui/material';
import {
  CheckCircle,
  Cancel,
  ErrorOutline,
  ExpandMore,
  TrendingUp,
  School,
  Code,
  Star,
} from '@mui/icons-material';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import axios from 'axios';

const API_BASE = 'http://localhost:8000/api/v1';

const getScoreColor = (score) => {
  if (score >= 80) return '#4caf50'; // Green
  if (score >= 60) return '#ffc107'; // Amber
  if (score >= 40) return '#ff9800'; // Orange
  return '#f44336'; // Red
};

const getScoreLabel = (score) => {
  if (score >= 85) return '🟢 Excellent Match';
  if (score >= 70) return '🟡 Good Match';
  if (score >= 50) return '🟠 Fair Match';
  return '🔴 Poor Match';
};

const ScoreVisualization = ({ analysisId, onLoading = () => {}, onError = () => {} }) => {
  const [results, setResults] = useState(null);
  const [recommendations, setRecommendations] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [polling, setPolling] = useState(true);

  useEffect(() => {
    let pollInterval;

    const fetchResults = async () => {
      try {
        const response = await axios.get(`${API_BASE}/results/${analysisId}`);
        setResults(response.data);
        setError(null);
        setPolling(false);

        // Fetch recommendations
        const recResponse = await axios.get(`${API_BASE}/recommendations/${analysisId}`);
        setRecommendations(recResponse.data);
      } catch (err) {
        if (err.response?.status === 202) {
          // Still processing
          onLoading(true);
        } else {
          setError(err.response?.data?.detail || 'Failed to fetch results');
          onError(err.response?.data?.detail || 'Failed to fetch results');
          setPolling(false);
        }
      } finally {
        setLoading(false);
      }
    };

    // Initial fetch
    fetchResults();

    // Poll every 2 seconds while processing
    if (polling) {
      pollInterval = setInterval(fetchResults, 2000);
    }

    return () => {
      if (pollInterval) clearInterval(pollInterval);
    };
  }, [analysisId, polling]);

  if (loading) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 2 }}>
          <CircularProgress size={60} />
          <Typography variant="h6">Analyzing your resume and job description...</Typography>
          <Typography variant="body2" color="textSecondary">
            This may take a few moments
          </Typography>
        </Box>
      </Container>
    );
  }

  if (error) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Alert severity="error">{error}</Alert>
      </Container>
    );
  }

  if (!results) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Alert severity="warning">No results available</Alert>
      </Container>
    );
  }

  const { match_score, score_breakdown, matched_skills, missing_skills } = results;

  const chartData = [
    { name: 'Skill Overlap', value: score_breakdown.skill_overlap_score },
    { name: 'Experience', value: score_breakdown.experience_relevance_score },
    { name: 'Semantic Match', value: score_breakdown.semantic_similarity_score },
    { name: 'ATS Keywords', value: score_breakdown.ats_keyword_score },
  ];

  const COLORS = ['#3f51b5', '#009688', '#673ab7', '#e91e63'];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Grid container spacing={4}>
        {/* Main Score Card */}
        <Grid item xs={12}>
          <Paper elevation={4} sx={{ p: 4, borderRadius: 2, background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', color: 'white' }}>
            <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
              <Box>
                <Typography variant="h5" sx={{ mb: 1 }}>
                  Job Match Score
                </Typography>
                <Typography variant="body2" sx={{ opacity: 0.9 }}>
                  {getScoreLabel(match_score)}
                </Typography>
              </Box>
              <Box sx={{ textAlign: 'center' }}>
                <Box sx={{ position: 'relative', display: 'inline-flex' }}>
                  <CircularProgress
                    variant="determinate"
                    value={match_score}
                    size={140}
                    thickness={4}
                    sx={{
                      color: getScoreColor(match_score),
                    }}
                  />
                  <Box
                    sx={{
                      top: 0,
                      left: 0,
                      bottom: 0,
                      right: 0,
                      position: 'absolute',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                    }}
                  >
                    <Typography variant="h3" component="div" sx={{ color: 'white', fontWeight: 'bold' }}>
                      {Math.round(match_score)}
                    </Typography>
                  </Box>
                </Box>
              </Box>
            </Box>
          </Paper>
        </Grid>

        {/* Score Breakdown Cards */}
        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Skill Overlap
                  </Typography>
                  <Typography variant="h5">{score_breakdown.skill_overlap_score.toFixed(0)}</Typography>
                </Box>
                <Code sx={{ fontSize: 40, color: '#3f51b5', opacity: 0.7 }} />
              </Box>
              <LinearProgress variant="determinate" value={score_breakdown.skill_overlap_score} sx={{ mt: 2 }} />
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Experience
                  </Typography>
                  <Typography variant="h5">{score_breakdown.experience_relevance_score.toFixed(0)}</Typography>
                </Box>
                <TrendingUp sx={{ fontSize: 40, color: '#009688', opacity: 0.7 }} />
              </Box>
              <LinearProgress variant="determinate" value={score_breakdown.experience_relevance_score} sx={{ mt: 2 }} />
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    Semantic Match
                  </Typography>
                  <Typography variant="h5">{score_breakdown.semantic_similarity_score.toFixed(0)}</Typography>
                </Box>
                <Star sx={{ fontSize: 40, color: '#673ab7', opacity: 0.7 }} />
              </Box>
              <LinearProgress variant="determinate" value={score_breakdown.semantic_similarity_score} sx={{ mt: 2 }} />
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <Card>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <Box>
                  <Typography color="textSecondary" gutterBottom>
                    ATS Keywords
                  </Typography>
                  <Typography variant="h5">{score_breakdown.ats_keyword_score.toFixed(0)}</Typography>
                </Box>
                <School sx={{ fontSize: 40, color: '#e91e63', opacity: 0.7 }} />
              </Box>
              <LinearProgress variant="determinate" value={score_breakdown.ats_keyword_score} sx={{ mt: 2 }} />
            </CardContent>
          </Card>
        </Grid>

        {/* Charts */}
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Score Breakdown
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis domain={[0, 100]} />
                <Tooltip />
                <Bar dataKey="value" fill="#8884d8" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Component Weights
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie data={chartData} cx="50%" cy="50%" labelLine={false} label={({ name, value }) => `${name}: ${value.toFixed(0)}`} outerRadius={80} fill="#8884d8" dataKey="value">
                  {COLORS.map((color, index) => (
                    <Cell key={`cell-${index}`} fill={color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        {/* Skills Section */}
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <CheckCircle sx={{ color: '#4caf50' }} /> Matched Skills
            </Typography>
            <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
              {matched_skills.length > 0 ? (
                matched_skills.map((skill, idx) => (
                  <Chip key={idx} label={skill} color="success" variant="outlined" />
                ))
              ) : (
                <Typography variant="body2" color="textSecondary">
                  No matched skills found
                </Typography>
              )}
            </Box>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
              <Cancel sx={{ color: '#f44336' }} /> Missing Skills
            </Typography>
            <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
              {missing_skills.length > 0 ? (
                missing_skills.map((skill, idx) => (
                  <Chip key={idx} label={skill} color="error" variant="outlined" />
                ))
              ) : (
                <Typography variant="body2" color="textSecondary">
                  Great! You have all required skills!
                </Typography>
              )}
            </Box>
          </Paper>
        </Grid>

        {/* Recommendations */}
        {recommendations && recommendations.recommendations.length > 0 && (
          <Grid item xs={12}>
            <Paper elevation={2} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom>
                Improvement Recommendations
              </Typography>
              <List>
                {recommendations.recommendations.slice(0, 5).map((rec, idx) => (
                  <ListItem key={idx}>
                    <ListItemIcon>
                      {rec.priority === 'high' ? (
                        <ErrorOutline sx={{ color: '#f44336' }} />
                      ) : (
                        <TrendingUp sx={{ color: '#ffc107' }} />
                      )}
                    </ListItemIcon>
                    <ListItemText
                      primary={rec.title}
                      secondary={rec.description}
                      primaryTypographyProps={{ variant: 'body2', fontWeight: 'bold' }}
                      secondaryTypographyProps={{ variant: 'caption' }}
                    />
                  </ListItem>
                ))}
              </List>
            </Paper>
          </Grid>
        )}
      </Grid>
    </Container>
  );
};

export default ScoreVisualization;
