from flask import Flask, render_template, request, jsonify
import openai
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 初始化Flask应用
app = Flask(__name__, template_folder='.', static_folder='.')

# 配置OpenAI客户端
client = openai.OpenAI(
    base_url=os.getenv('OPENAI_BASE_URL', 'https://api-inference.modelscope.cn/v1'),
    api_key=os.getenv('OPENAI_API_KEY', 'ms-688a6f0e-41aa-4796-a501-55a8caf5baf3'),
)

# 故事背景选项
story_settings = [
    "现代都市：繁华的城市中，每个人都在为生活奔波，隐藏着各种秘密和机遇。",
    "古风武侠：江湖恩怨，快意恩仇，武林中掀起一场腥风血雨。",
    "科幻未来：科技高度发达的未来世界，人类与人工智能共存的时代。",
    "奇幻冒险：充满魔法和神秘生物的奇幻世界，等待勇敢者的探索。",
    "历史穿越：意外穿越到某个历史朝代，见证重大历史事件的发生。"
]

# 预设身份选项
character_presets = {
    "现代都市": [
        "普通上班族：朝九晚五的生活，内心渴望改变。",
        "创业者：充满激情，正在为梦想奋斗。",
        "记者：追寻真相，揭露城市背后的秘密。",
        "医生：救死扶伤，面对各种医疗挑战。",
        "学生：即将毕业，对未来充满期待和迷茫。"
    ],
    "古风武侠": [
        "名门正派弟子：恪守门规，正直善良。",
        "魔教中人：亦正亦邪，行事不拘一格。",
        "江湖郎中：行走江湖，悬壶济世。",
        "刺客：身手矫健，背负着不为人知的过去。",
        "商人：富甲一方，在江湖中也有一定影响力。"
    ],
    "科幻未来": [
        "科学家：致力于研究前沿科技。",
        "人工智能：拥有自我意识的AI。",
        "星际探险家：探索宇宙的奥秘。",
        "反抗军成员：对抗压迫统治。",
        "普通市民：在高科技时代生活的普通人。"
    ],
    "奇幻冒险": [
        "魔法师：掌握古老的魔法技艺。",
        "战士：勇敢无畏，擅长近战。",
        "盗贼：身手敏捷，擅长潜行和开锁。",
        "牧师：拥有治愈能力，信仰坚定。",
        "吟游诗人：游历四方，收集各种传说。"
    ],
    "历史穿越": [
        "普通现代人：意外穿越，努力适应古代生活。",
        "宫廷侍卫：保护皇室安全。",
        "文人墨客：才华横溢，结交天下名士。",
        "商人：在古代经商，积累财富。",
        "侠女/侠客：行侠仗义，打抱不平。"
    ]
}

@app.route('/')
def index():
    return render_template('story_agent.html', settings=story_settings, presets=character_presets)

@app.route('/get_presets', methods=['POST'])
def get_presets():
    setting = request.json.get('setting')
    
    # 从完整描述中提取简短名称作为键
    # 查找第一个冒号的位置，如果没有冒号则使用整个字符串
    colon_index = setting.find('：')
    if colon_index != -1:
        setting_key = setting[:colon_index].strip()
    else:
        setting_key = setting.strip()
    
    # 查找对应的角色预设
    presets = character_presets.get(setting_key, [])
    return jsonify({'presets': presets})

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    setting = request.json.get('setting')
    character = request.json.get('character')
    
    # 构建系统提示
    system_prompt = f"""
    你是一个故事创作助手，帮助用户进行文字roleplay。
    
    故事背景：{setting}
    用户身份：{character}
    
    请以白描的风格回应，避免使用大量浮夸的辞藻。
    保持对话的连贯性和情境的真实感。
    根据用户的输入推进故事情节，提供合理的发展方向。
    可以适当加入环境描写和细节，但要简洁明了。
    """
    
    # 构建消息列表
    messages = [
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_message}
    ]
    
    try:
        # 调用API获取响应
        response = client.chat.completions.create(
            model='Qwen/Qwen3-Next-80B-A3B-Thinking',
            messages=messages,
            stream=False
        )
        
        # 提取响应内容
        if response.choices and response.choices[0].message:
            ai_response = response.choices[0].message.content
            return jsonify({'response': ai_response})
        else:
            return jsonify({'response': '抱歉，我暂时无法生成响应。'})
    except Exception as e:
        return jsonify({'response': f'发生错误：{str(e)}'})

if __name__ == '__main__':
    # 创建HTML模板文件
    html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>故事创作智能体</title>
    <style>
        body {
            font-family: 'Microsoft YaHei', sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1000px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f8f8f5; /* 米白色背景 */
        }
        h1 {
            text-align: center;
            color: #1a73e8; /* 蓝色标题 */
            margin-bottom: 30px;
            border-bottom: 2px solid #1a73e8;
            padding-bottom: 10px;
        }
        h2 {
            color: #1a73e8; /* 蓝色副标题 */
            margin-top: 0;
        }
        .container {
            background-color: #fcfcf9; /* 米白色容器 */
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            padding: 30px;
            border: 1px solid #e0e0d5;
        }
        .settings {
            margin-bottom: 30px;
        }
        .setting-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #333;
        }
        select {
            width: 100%;
            padding: 10px;
            border: 1px solid #c0c0b5;
            border-radius: 4px;
            font-size: 16px;
            background-color: white;
            transition: border-color 0.3s;
        }
        select:focus {
            outline: none;
            border-color: #1a73e8;
            box-shadow: 0 0 0 2px rgba(26, 115, 232, 0.2);
        }
        .chat-container {
            margin-top: 30px;
        }
        #chat-box {
            height: 400px;
            overflow-y: auto;
            border: 1px solid #c0c0b5;
            border-radius: 4px;
            padding: 15px;
            background-color: white;
            margin-bottom: 20px;
        }
        .message {
            margin-bottom: 15px;
            padding: 10px 15px;
            border-radius: 8px;
            max-width: 80%;
        }
        .user-message {
            background-color: #1a73e8; /* 蓝色用户消息 */
            color: white;
            margin-left: auto;
        }
        .ai-message {
            background-color: #f0f0ea;
            color: #333;
            border-left: 4px solid #1a73e8;
        }
        .input-group {
            display: flex;
        }
        #user-input {
            flex: 1;
            padding: 12px;
            border: 1px solid #c0c0b5;
            border-radius: 4px 0 0 4px;
            font-size: 16px;
            transition: border-color 0.3s;
        }
        #user-input:focus {
            outline: none;
            border-color: #1a73e8;
        }
        #send-btn {
            padding: 12px 24px;
            background-color: #1a73e8; /* 蓝色按钮 */
            color: white;
            border: none;
            border-radius: 0 4px 4px 0;
            cursor: pointer;
            font-size: 16px;
            transition: background-color 0.3s;
        }
        #send-btn:hover {
            background-color: #1557b0;
        }
        .loading {
            text-align: center;
            color: #1a73e8;
            padding: 10px;
            font-style: italic;
        }
    </style>
</head>
<body>
    <h1>故事创作智能体</h1>
    <div class="container">
        <div class="settings">
            <h2>故事设置</h2>
            <div class="setting-group">
                <label for="story-setting">选择故事背景：</label>
                <select id="story-setting" onchange="updatePresets()">
                    <option value="">请选择故事背景</option>
                    {% for setting in settings %}
                    <option value="{{ setting }}">{{ setting }}</option>
                    {% endfor %}
                </select>
            </div>
            <div class="setting-group">
                <label for="character-preset">选择角色身份：</label>
                <select id="character-preset">
                    <option value="">请先选择故事背景</option>
                </select>
            </div>
        </div>
        
        <div class="chat-container">
            <h2>对话</h2>
            <div id="chat-box"></div>
            <div class="input-group">
                <input type="text" id="user-input" placeholder="输入你的对话内容...">
                <button id="send-btn" onclick="sendMessage()">发送</button>
            </div>
        </div>
    </div>

    <script>
        // 更新角色预设列表
        function updatePresets() {
            const settingSelect = document.getElementById('story-setting');
            const setting = settingSelect.options[settingSelect.selectedIndex].value;
            const presetSelect = document.getElementById('character-preset');
            
            // 清空现有选项
            presetSelect.innerHTML = '<option value="">请选择角色身份</option>';
            
            if (setting) {
                // 显示加载状态
                presetSelect.innerHTML = '<option value="">加载中...</option>';
                
                // 发送请求获取预设
                fetch('/get_presets', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ setting: setting })
                })
                .then(response => {
                    if (!response.ok) {
                        throw new Error('网络响应错误');
                    }
                    return response.json();
                })
                .then(data => {
                    // 更新选项
                    presetSelect.innerHTML = '<option value="">请选择角色身份</option>';
                    if (data.presets && data.presets.length > 0) {
                        data.presets.forEach(preset => {
                            const option = document.createElement('option');
                            option.value = preset;
                            option.textContent = preset;
                            presetSelect.appendChild(option);
                        });
                    } else {
                        presetSelect.innerHTML = '<option value="">暂无可用角色</option>';
                    }
                })
                .catch(error => {
                    console.error('获取预设失败:', error);
                    presetSelect.innerHTML = '<option value="">加载失败，请重试</option>';
                });
            }
        }
        
        // 发送消息
        function sendMessage() {
            const userInput = document.getElementById('user-input').value;
            const setting = document.getElementById('story-setting').value;
            const character = document.getElementById('character-preset').value;
            const chatBox = document.getElementById('chat-box');
            
            // 验证输入
            if (!setting) {
                alert('请先选择故事背景');
                return;
            }
            if (!character) {
                alert('请先选择角色身份');
                return;
            }
            if (!userInput.trim()) {
                alert('请输入对话内容');
                return;
            }
            
            // 添加用户消息到聊天框
            const userMessageDiv = document.createElement('div');
            userMessageDiv.className = 'message user-message';
            userMessageDiv.textContent = userInput;
            chatBox.appendChild(userMessageDiv);
            
            // 清空输入框
            document.getElementById('user-input').value = '';
            
            // 滚动到底部
            chatBox.scrollTop = chatBox.scrollHeight;
            
            // 添加加载状态
            const loadingDiv = document.createElement('div');
            loadingDiv.className = 'loading';
            loadingDiv.textContent = '正在生成响应...';
            chatBox.appendChild(loadingDiv);
            chatBox.scrollTop = chatBox.scrollHeight;
            
            // 发送请求到服务器
            fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: userInput,
                    setting: setting,
                    character: character
                })
            })
            .then(response => response.json())
            .then(data => {
                // 移除加载状态
                chatBox.removeChild(loadingDiv);
                
                // 添加AI响应到聊天框
                const aiMessageDiv = document.createElement('div');
                aiMessageDiv.className = 'message ai-message';
                aiMessageDiv.textContent = data.response;
                chatBox.appendChild(aiMessageDiv);
                
                // 滚动到底部
                chatBox.scrollTop = chatBox.scrollHeight;
            })
            .catch(error => {
                // 移除加载状态
                chatBox.removeChild(loadingDiv);
                
                // 显示错误消息
                const errorDiv = document.createElement('div');
                errorDiv.className = 'message ai-message';
                errorDiv.textContent = '发生错误，请重试';
                chatBox.appendChild(errorDiv);
                
                // 滚动到底部
                chatBox.scrollTop = chatBox.scrollHeight;
            });
        }
        
        // 监听回车键发送消息
        document.getElementById('user-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    </script>
</body>
</html>'''
    
    # 写入HTML文件
    with open('story_agent.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # 获取端口，优先使用环境变量中的PORT（云平台通常使用这个变量）
    port = int(os.getenv('PORT', 5000))
    
    print(f"启动服务器，访问 http://localhost:{port}")
    # 生产环境不要启用debug=True
    is_debug = os.getenv('FLASK_ENV') != 'production'
    app.run(debug=is_debug, host='0.0.0.0', port=port)