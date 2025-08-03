const express = require('express');
const router = express.Router();
const controller = require('../controllers/userController');

router.get('/users', controller.getAllUsers);
router.get('/user/:id', controller.getUser);
router.post('/users', controller.createUser);
router.put('/user/:id', controller.updateUser);
router.delete('/user/:id', controller.deleteUser);
router.post('/login', controller.login);

module.exports = router;