const mongoose = require("mongoose");
const Scheme = mongoose.Schema;

const cardSchema = new Schema({
  id: {
    type: String,
    required: true,
  },
  name: {
    type: String,
    required: true,
  },
  rarity: {
    type: String,
    required: true,
  },
  image: {
    type: String,
    required: true,
  },
  level: {
    type: String,
    required: true,
  },
  cost: {
    type: String,
    required: true,
  },
  card_type: {
    type: String,
    required: true,
  },
  ap: {
    type: String,
    required: true,
  },
  hp: {
    type: String,
    required: true,
  },
  text: {
    type: [String],
    required: true,
  },
  zone: {
    type: String,
    required: true,
  },
  trait: {
    type: String,
    required: true,
  },
  card_link: {
    type: String,
    required: true,
  },
  source_title: {
    type: String,
    required: true,
  },
  set_name: {
    type: String,
    required: true,
  },
});

const Card = mongoose.modle("Card", cardSchema);

module.exports = Card;
