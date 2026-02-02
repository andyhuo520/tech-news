const axios = require('axios');

async function test() {
  const token = 't-g10422bD5CVMRCQLZJX4Z7S7ESC46SYXSWWBQCWC';
  const messageId = 'om_x100b5735a75da0a4b3b2685b48bd505';  // 用刚才成功的消息ID
  
  const markdownContent = `# 广州→海口机票推荐

## 2月10日 低价航班

| 航空公司 | 航班号 | 起飞-到达 | 价格 |
|---------|--------|----------|------|
| 南方航空 | CZ6786 | 11:30-13:05 | ¥1350 |
| 海南航空 | HU7002 | 07:55-09:30 | ¥1240 |
| 深圳航空 | ZH8995 | 07:30-09:00 | ¥1290 |

推荐选择 **HU7002** 或 **CZ6786**，时间好且价格适中。`;

  const payload = {
    msg_type: 'interactive',
    card: {
      header: {
        title: {
          tag: 'plain_text',
          content: '机票查询结果'
        }
      },
      elements: [
        {
          tag: 'markdown',
          content: markdownContent
        }
      ]
    }
  };

  try {
    const res = await axios.post(
      `https://open.feishu.cn/open-apis/im/v1/messages/${messageId}/reply`,
      payload,
      {
        headers: { 
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json' 
        }
      }
    );
    console.log('✅ 卡片消息发送成功！消息ID:', res.data.data?.message_id);
  } catch (e) {
    console.error('❌ 失败:', JSON.stringify(e.response?.data, null, 2));
  }
}

test();
