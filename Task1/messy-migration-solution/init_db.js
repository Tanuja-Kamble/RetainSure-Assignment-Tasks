const { sequelize } = require('./config/database');
require('./models/User');

sequelize.sync({ force: true }).then(() => {
  console.log("Database initialized.");
});