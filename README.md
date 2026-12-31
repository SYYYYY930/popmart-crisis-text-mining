# Pop Mart Livestream Crisis: Text Mining of RedNote Comments

In November 2025, a Pop Mart employee was caught on a livestream calling a ¥79 phone charm overpriced. I analyzed 4,466 RedNote comments to see what people were angry about.

**Finding:** 64.9% of topic keyword mentions were about consumer psychology and price. Only 13.6% were about the product itself.

![Topic shares](figures/topic_shares.png)

![Bigram word cloud](figures/wordcloud_bigrams.jpg)

The top phrase was "有人 买单" ("someone will pay for it"), a colleague's reply on the livestream.

**Method:** regex cleaning → `jieba` segmentation with a custom dictionary → n-gram counts → rule-based topic classification

**Run:** `pip install -r requirements.txt`, then `python src/text_mining.py`

**Note:** Results are from my 2025 course paper at Fudan University. The code is a 2026 rebuild of that method. It runs on made-up sample comments, since the raw data is not included.
