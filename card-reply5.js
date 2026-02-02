const axios = require('axios');

async function test() {
  const token = 't-g10422bD5CVMRCQLZJX4Z7S7ESC46SYXSWWBQCWC';
  const messageId = 'om_x100b5735a75da0a4b3b2685b48bd505';
  
  // 飞书卡片格式
  const payload = {
    msg_type: 'interactive',
    content: JSON.stringify({ text: '测试' }),
    card: {
      elements: [
        {
          tag: 'div',
          text: {
            tag: 'lark_md',
            content: 'Hello World **bold** and *italic*'
          }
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
    console.log('✅ 成功！消息ID:', res.data.data?.message_id);
  } catch (e) {
    console.error('❌ 失败:', JSON.stringify(e.response?.data, null, 2));
  }
}

test();
