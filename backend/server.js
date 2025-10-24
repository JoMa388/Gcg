const dbUrl = process.env.MONGO_URI;
const express = require("express");
const mongoose = require("mongoose");
const cors = require("cors");
const api = require("./api");
const app = express();

app.use(cors());
app.use(express.json());

app.use("/api", api);
mongoose
  .connect(dbUrl)
  .then((result) =>
    app.listen(8000, () => {
      console.log("Server Started on port 8000");
    }),
  )
  .catch((err) => console.log(err));

app.get("/", (req, res) => {
  res.send({ message: "Landing Page", status: "success" });
});
