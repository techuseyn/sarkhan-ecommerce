const brain = require('brain.js');
const fs = require('fs');

const trainingData = [
  { input: { failedAuth: 0, suspiciousPaths: 0, requestRate: 0.1 }, output: { normal: 1 } },
  { input: { failedAuth: 0, suspiciousPaths: 0, requestRate: 0.2 }, output: { normal: 1 } },
  { input: { failedAuth: 0.1, suspiciousPaths: 0, requestRate: 0.2 }, output: { normal: 1 } },
  { input: { failedAuth: 0, suspiciousPaths: 0.1, requestRate: 0.3 }, output: { normal: 1 } },
  { input: { failedAuth: 0.6, suspiciousPaths: 0.4, requestRate: 0.8 }, output: { suspicious: 1 } },
  { input: { failedAuth: 0.9, suspiciousPaths: 0.2, requestRate: 0.9 }, output: { suspicious: 1 } },
  { input: { failedAuth: 1, suspiciousPaths: 1, requestRate: 1 }, output: { suspicious: 1 } },
  { input: { failedAuth: 0.4, suspiciousPaths: 0.9, requestRate: 0.7 }, output: { suspicious: 1 } },
];

const net = new brain.NeuralNetwork();
net.train(trainingData);

fs.writeFileSync('model.json', JSON.stringify(net.toJSON()));
console.log('Model trained and saved successfully');
