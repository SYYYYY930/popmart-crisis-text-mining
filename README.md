# Pop Mart Livestream Crisis: Text Mining of RedNote Comments

In November 2025, two Pop Mart employees thought their livestream had ended. One held up a ¥79 phone charm and said the price was a bit much. Her colleague replied, "It's fine, someone will pay for it." Viewers recorded the 12-second exchange, and it quickly became a PR crisis. I analyzed 4,466 RedNote comments to see what people were angry about.

## Key findings

**1. The debate was about psychology and price, not the product.** Consumer psychology (34.3%) and price sensitivity (30.6%) made up 64.9% of topic keyword mentions. The product itself was only 13.6%.

![Topic shares](figures/topic_shares.png)

**2. The colleague's reply was the trigger.** "有人 买单" (someone will pay) was the top two-word phrase with 168 mentions, far ahead of the next one (48).

![Top two-word phrases](figures/top_bigrams.png)

**3. ¥79 became a symbol.** "贵" (expensive) appeared 533 times and "79" 462 times. Commenters also echoed the earlier controversy over a ¥79 eyebrow pencil, which added to the anger. Phrases quoting it, such as "哪里贵了" (how is it expensive) and "有没有努力工作" (did you work hard), are highlighted below.

![Top three-word phrases](figures/top_trigrams.png)

**4. People sided with the employee and felt exploited.** "实话" (the truth) appeared 244 times. "韭菜" (slang for people who are easily fleeced) appeared 136 times.

**5. Some criticism was about the business model.** "品牌 溢价" (brand premium, 17) and "饥饿 营销" (scarcity marketing, 14) were among the top 15 two-word phrases.

![Top 25 words](figures/top_words.png)

### Word clouds 词云

| | Chinese 中文原图 | English 英文版 |
|---|---|---|
| Words 单词 | ![](figures/wordcloud_words.jpg) | ![](figures/wordcloud_words_en.png) |
| Phrases 短语 | ![](figures/wordcloud_bigrams.jpg) | ![](figures/wordcloud_bigrams_en.png) |

*The Chinese clouds are from the original paper. The English ones show translations of the most frequent terms, sized by the counts in the paper.*

## Conclusions

- High markups on blind-box products were the underlying cause. The livestream only set it off.
- Social media turned a pricing complaint into a story about corporate arrogance.
- The company's response covered procedure (an internal review, no firing) but did not explain the price.

## Recommendations

- **Company:** explain what goes into the price, and answer the pricing question directly in a crisis instead of using a template statement.
- **Platforms and industry:** review misleading scarcity claims and set shared standards for disclosing blind-box odds.
- **Regulators:** require published odds and set spending limits for minors.

## Method

Regex cleaning → `jieba` segmentation with a custom dictionary → n-gram counts → rule-based topic classification

| Dictionary category 词典类别 | Examples 示例 |
|---|---|
| Brand and IP 品牌与核心 IP | 泡泡玛特 (Pop Mart), 拉布布 (Labubu), 星星人 (Twinkle Twinkle) |
| Event terms 事件词汇 | 79元手机链 (¥79 phone charm), 79元眉笔 (¥79 eyebrow pencil) |
| Consumer slang 消费热词 | 韭菜 (easily fleeced), 智商税 (a rip-off), 情绪价值 (emotional value) |
| Memes 网络热梗 | 哪里贵了 (how is it expensive), 工资涨没涨 (did your pay go up) |
| Negations 否定短语 | 不买 (won't buy), 不喜欢 (don't like) |

To run the code: `pip install -r requirements.txt`, then `python src/text_mining.py`

## Notes

- Results are from my 2025 course paper at Fudan University. The code is a 2026 rebuild of that method. It runs on made-up sample comments, since the raw data is not included.
- The comments come from five posts on one platform, so they do not represent all consumers.
