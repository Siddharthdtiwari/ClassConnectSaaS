const mongoose = require('mongoose');

// Anonymous page-view counters. One document per counter key: no IPs, cookies or user data are stored.
//   total          all-time views
//   d:YYYY-MM-DD   views per day (IST)
//   p:/some/path   views per page
// Local development writes under a "dev:" prefix so test hits never touch the real numbers.
const pageViewSchema = new mongoose.Schema({
  key: { type: String, required: true, unique: true },
  count: { type: Number, default: 0 }
}, { versionKey: false });

module.exports = mongoose.models.PageView || mongoose.model('PageView', pageViewSchema);
