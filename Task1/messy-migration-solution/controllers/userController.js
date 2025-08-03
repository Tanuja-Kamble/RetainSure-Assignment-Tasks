const User = require('../models/User');
const { hashPassword, comparePassword } = require('../utils/hash');

exports.getAllUsers = async (req, res) => {
  const users = await User.findAll({ attributes: ['id', 'name'] });
  res.json(users);
};

exports.getUser = async (req, res) => {
  const user = await User.findByPk(req.params.id, { attributes: ['id', 'name'] });
  if (!user) return res.status(404).json({ message: 'User not found' });
  res.json(user);
};

exports.createUser = async (req, res) => {
  const { name, password } = req.body;
  const hashed = await hashPassword(password);
  const user = await User.create({ name, password: hashed });
  res.status(201).json({ id: user.id, name: user.name });
};

exports.updateUser = async (req, res) => {
  const user = await User.findByPk(req.params.id);
  if (!user) return res.status(404).json({ message: 'User not found' });

  const { name, password } = req.body;
  if (name) user.name = name;
  if (password) user.password = await hashPassword(password);
  await user.save();

  res.json({ id: user.id, name: user.name });
};

exports.deleteUser = async (req, res) => {
  const deleted = await User.destroy({ where: { id: req.params.id } });
  if (!deleted) return res.status(404).json({ message: 'User not found' });
  res.status(204).send();
};

exports.login = async (req, res) => {
  const { name, password } = req.body;
  const user = await User.findOne({ where: { name } });
  if (!user || !(await comparePassword(password, user.password))) {
    return res.status(401).json({ message: 'Invalid credentials' });
  }
  res.json({ message: 'Login successful', userId: user.id });
};