const brain = require('brain.js');
const fs = require('fs');
const path = require('path');

const model = JSON.parse(fs.readFileSync(path.join(__dirname, 'model.json')));
const net = new brain.NeuralNetwork();
net.fromJSON(model);

const logsPath = path.join(__dirname, '../backend/app/logs/logs.json');
const lines = fs.readFileSync(logsPath, 'utf-8').trim().split('\n').filter(Boolean);
const logs = lines.map(line => { try { return JSON.parse(line); } catch { return null; } }).filter(Boolean);

const knownPaths = ['/products', '/purchases', '/customers/register', '/customers/login', '/monitor/threat-report', '/'];

const ipStats = {};

for (const log of logs) {
    const ip = log.ip;
    if (!ipStats[ip]) {
        ipStats[ip] = { failedAuth: 0, suspiciousPaths: 0, totalRequests: 0, firstSeen: log.timestamp, lastSeen: log.timestamp };
    }
    ipStats[ip].totalRequests++;
    ipStats[ip].lastSeen = log.timestamp;
    if (log.status_code === 401) ipStats[ip].failedAuth++;
    if (!knownPaths.includes(log.endpoint)) ipStats[ip].suspiciousPaths++;
}

const results = {};

for (const [ip, stats] of Object.entries(ipStats)) {
    const durationMs = new Date(stats.lastSeen) - new Date(stats.firstSeen) || 1000;
    const requestRate = Math.min(stats.totalRequests / (durationMs / 1000), 1.0);

    const input = {
        failedAuth: Math.min(stats.failedAuth / 10, 1),
        suspiciousPaths: Math.min(stats.suspiciousPaths / 10, 1),
        requestRate: requestRate
    };

    const output = net.run(input);
    const verdict = (output.suspicious || 0) > 0.5 ? 'suspicious' : 'normal';

    results[ip] = {
        totalRequests: stats.totalRequests,
        failedAuth: stats.failedAuth,
        suspiciousPaths: stats.suspiciousPaths,
        normal: parseFloat((output.normal || 0).toFixed(4)),
        suspicious: parseFloat((output.suspicious || 0).toFixed(4)),
        verdict: verdict
    };
}

console.log(JSON.stringify(results));