import React, { useState, useCallback } from 'react';
import { 
  View, 
  Text, 
  StyleSheet, 
  FlatList, 
  TouchableOpacity, 
  SafeAreaView, 
  StatusBar 
} from 'react-native';

/**
 * 🛠️ 10-1.APP代碼底層架構 (Code-CRF v9.0) 實作
 * 核心任務：炊事組行程調度與母語文化整合
 */

// 1. 根據圖檔定義行程數據 (符合遍歷性原則：確保數據結構穩定)
const COOKING_DATA = [
  { 
    id: '1', 
    time: '15:30', 
    title: '營地建設', 
    desc: '炊事區配置與裝備清點', 
    instructor: 'Falahan (黃曙珍)',
    isEssential: true 
  },
  { 
    id: '2', 
    time: '16:00', 
    title: '食材處理', 
    desc: '去鱗、清洗、內臟處理', 
    vocab: 'foting (魚) / kalang (螃蟹)',
    instructor: 'Falahan (黃曙珍)',
    isEssential: true 
  },
  { 
    id: '3', 
    time: '17:00', 
    title: '無具野炊', 
    desc: '生火、石煮法或竹筒料理', 
    instructor: 'Falahan (黃曙珍)',
    isEssential: true 
  },
  { 
    id: '4', 
    time: '18:30', 
    title: '部落晚宴', 
    desc: '共食文化體驗與分享', 
    isEssential: false 
  }
];

// 2. UIUX-CRF v9.0 大地色系主題配置
const COLORS = {
  primary: '#5D4037',    // 深土棕 (決策核心)
  secondary: '#8D6E63',  // 淺土棕 (輔助)
  background: '#EFEBE9', // 溫潤沙皮底色
  accent: '#006064',     // 海洋深青 (文化標註色)
  card: '#FFFFFF',       // 卡片純淨白
  textMain: '#2D2D2D',   // 高對比閱讀黑
  completed: '#BDBDBD'   // 已完成狀態灰
};

export default function CookingScheduleApp() {
  const [tasks, setTasks] = useState(COOKING_DATA);

  // 🏃‍♀️ 紅皇后監測：使用 useCallback 避免不必要的 Re-render
  const toggleTask = useCallback((id) => {
    setTasks(prev => prev.map(task => 
      task.id === id ? { ...task, completed: !task.completed } : task
    ));
  }, []);

  const renderItem = ({ item }) => (
    <TouchableOpacity 
      style={[styles.card, item.completed && styles.cardDone]} 
      onPress={() => toggleTask(item.id)}
      activeOpacity={0.8}
    >
      {/* 10-3: 轉換心臟區 (左側時間軸) */}
      <View style={styles.timeTracker}>
        <Text style={[styles.timeText, item.completed && styles.textDone]}>{item.time}</Text>
        <View style={[styles.dot, item.completed && styles.dotDone]} />
      </View>

      {/* 任務內容區 */}
      <View style={styles.content}>
        <Text style={[styles.title, item.completed && styles.textDone]}>{item.title}</Text>
        <Text style={styles.desc}>{item.desc}</Text>
        
        {/* 文化/教育層級 (MVP Testing) */}
        {item.vocab && (
          <View style={styles.vocabBadge}>
            <Text style={styles.vocabText}>🐚 母語標記：{item.vocab}</Text>
          </View>
        )}
        
        {item.instructor && (
          <Text style={styles.instructorText}>👨‍🏫 講師：{item.instructor}</Text>
        )}
      </View>

      {/* 10-3: 極致剝奪摩擦力 (大型點擊勾選區) */}
      <View style={[styles.checkbox, item.completed && styles.checkboxActive]}>
        {item.completed && <Text style={styles.checkMark}>✓</Text>}
      </View>
    </TouchableOpacity>
  );

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar barStyle="light-content" />
      
      {/* Header 採用大地色系 */}
      <View style={styles.header}>
        <Text style={styles.headerTitle}>海～我們的冰箱</Text>
        <Text style={styles.headerSubtitle}>炊事組：文化採集與烹調行程</Text>
      </View>

      <FlatList
        data={tasks}
        renderItem={renderItem}
        keyExtractor={item => item.id}
        contentContainerStyle={styles.listPadding}
      />
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: COLORS.background },
  header: { 
    backgroundColor: COLORS.primary, 
    padding: 25, 
    borderBottomLeftRadius: 30, 
    borderBottomRightRadius: 30,
    elevation: 10 
  },
  headerTitle: { fontSize: 24, fontWeight: 'bold', color: '#FFF' },
  headerSubtitle: { fontSize: 14, color: '#D7CCC8', marginTop: 5 },
  listPadding: { padding: 16 },
  card: {
    backgroundColor: COLORS.card,
    borderRadius: 15,
    padding: 16,
    marginBottom: 16,
    flexDirection: 'row',
    alignItems: 'center',
    // 10-4: 增加視覺陰影 (穩定度感)
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 5,
    elevation: 3
  },
  cardDone: { backgroundColor: '#F5F5F5' },
  timeTracker: { alignItems: 'center', marginRight: 15, width: 50 },
  timeText: { fontSize: 16, fontWeight: 'bold', color: COLORS.primary },
  dot: { width: 8, height: 8, borderRadius: 4, backgroundColor: COLORS.secondary, marginTop: 5 },
  dotDone: { backgroundColor: COLORS.completed },
  content: { flex: 1 },
  title: { fontSize: 18, fontWeight: '700', color: COLORS.textMain },
  desc: { fontSize: 14, color: '#666', marginTop: 2 },
  vocabBadge: { 
    backgroundColor: '#E0F2F1', 
    paddingHorizontal: 8, 
    paddingVertical: 4, 
    borderRadius: 5, 
    marginTop: 8,
    alignSelf: 'flex-start'
  },
  vocabText: { color: COLORS.accent, fontSize: 12, fontWeight: '600' },
  instructorText: { fontSize: 12, color: COLORS.secondary, marginTop: 5, fontStyle: 'italic' },
  checkbox: {
    width: 30,
    height: 30,
    borderRadius: 15,
    borderWidth: 2,
    borderColor: COLORS.primary,
    justifyContent: 'center',
    alignItems: 'center'
  },
  checkboxActive: { backgroundColor: COLORS.primary },
  checkMark: { color: '#FFF', fontWeight: 'bold' },
  textDone: { color: COLORS.completed, textDecorationLine: 'line-through' }
});
