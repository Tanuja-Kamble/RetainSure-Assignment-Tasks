const express = require('express');
const bodyParser = require('body-parser');
const userRoutes = require('./routes/userRoutes');
const { sequelize } = require('./config/database');

const app = express();
app.use(bodyParser.json());

app.get('/', (req, res) => res.send({ status: 'ok' }));
app.use('/', userRoutes);

const startServer = async () => {
  await sequelize.sync();
  app.listen(5000, () => console.log('API running on http://localhost:5000'));
};

startServer();