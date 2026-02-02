const axios = require('axios');

// 配置
const APP_ID = 'cli_a9f5d04531b81bd6';
const APP_SECRET = 'WNZr6VIGwwIgqOdp12nvPbytQOb1L0yb';
const RECIPIENT_USER_ID = 'ou_393c62a8dffc35ee355dd644f1dcd535';

// 获取tenant_access_token
async function getToken() {
  const res = await axios.post('https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal', {
    app_id: APP_ID,
    app_secret: APP_SECRET
  });
  return res.data.tenant_access_token;
}

// 发送卡片消息（支持Markdown）
async function sendCardMessage(token) {
  // 简单测试
  const simpleMarkdown = '### 测试标题\n这是一个**粗体**和*斜体*的测试。\n- 项目1\n- 项目2';

  const payload = {
    receive_id_type: 'open_id',
    msg_type: 'interactive',
    card: {
      config: {
        wide_screen_mode: true
      },
      header: {
        title: {
          tag: 'plain_text',
          content: '测试卡片'
        }
      },
      elements: [
        {
          tag: 'div',
          fields: [
            {
              is_short: false,
              text: {
                tag: 'lark_md',
                content: simpleMarkdown
              }
            }
          ]
        }
      ]
    }
  };

  const res = await axios.post(
    `https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id`,
    payload,
    {
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      }
    }
  );
  return res.data;
}

// 主函数
async function main() {
  try {
    console.log('1. 获取access token...');
    const token = await getToken();
    console.log('✅ Token获取成功');

    console.log('2. 发送卡片消息...');
    const result = await sendCardMessage(token);
    console.log('✅ 消息发送成功');
    console.log('消息ID:', result.data.message_id);
  } catch (error) {
    console.error('❌ 错误:', error.response?.data || error.message);
  }
}

main();
