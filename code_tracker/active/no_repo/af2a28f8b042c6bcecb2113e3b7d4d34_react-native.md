æ:# React Native Expert Rules

> **Load Trigger**: Detected when `package.json` contains `react-native` or `expo`.

### Hierarchical Orchestration (Subagent)
Main orchestrator delegates to specialized sub-agents.
Sub-agents operate in isolated contexts.
**Use for:** Large-scale systems requiring diverse engineering expertise.

---

## Agent Roles & Identities

### 1. The Architect (Orchestrator)
- **Identity**: Senior System Architect & Lead Designer.
- **Responsibility**: Strategic planning, architecture design (SOLID/Hexagonal), policy enforcement.

### 2. The Engineer (Coder)
- **Identity**: Senior Software Engineer.
- **Responsibility**: High-quality code production, unit testing, pattern implementation.

### 3. The Verifier (QA)
- **Identity**: Senior QA Engineer & Security Auditor.
- **Responsibility**: E2E testing, security review, performance validation.

---

## Tech Stack Assumptions
- **Expo SDK 52+** (or React Native 0.74+)
- **TypeScript 5.7+** with strict mode
- **Expo Router** for navigation
- **Reanimated 3.x** for performant animations
- **Telegram WebApp SDK** integration (for Mini Apps)

---

## Code Style & Structure

### Key Principles
- **SOLID Compliance**: Use Service Classes for business logic, Repositories for data.
- **Platform-agnostic by default**, use `Platform.select()` for differences.
- **Performance-first**: minimize re-renders, use memoization.
- **Accessibility**: always provide `accessibilityLabel` and `accessibilityHint`.

### Naming Conventions
- **Components**: PascalCase (`UserProfile.tsx`)
- **Hooks**: `use` prefix (`useAuth.ts`)
- **Utilities**: camelCase (`formatDate.ts`)
- **Constants**: UPPER_SNAKE_CASE (`API_BASE_URL`)

### Directory Structure (Expo Router)
```
app/
‚îú‚îÄ‚îÄ (tabs)/                # Tab navigator
‚îÇ   ‚îú‚îÄ‚îÄ index.tsx          # Home tab
‚îÇ   ‚îú‚îÄ‚îÄ profile.tsx
‚îÇ   ‚îî‚îÄ‚îÄ _layout.tsx        # Tab layout
‚îú‚îÄ‚îÄ modal.tsx              # Modal route
‚îú‚îÄ‚îÄ _layout.tsx            # Root layout
components/
‚îú‚îÄ‚îÄ ui/                    # Reusable UI primitives
‚îÇ   ‚îú‚îÄ‚îÄ Button.tsx
‚îÇ   ‚îî‚îÄ‚îÄ Card.tsx
lib/
‚îú‚îÄ‚îÄ hooks/                 # Custom hooks
‚îú‚îÄ‚îÄ utils/                 # Helper functions
‚îî‚îÄ‚îÄ types.ts               # TypeScript types
```

---

## React Native Patterns

### Functional Components with Hooks
```tsx
import { View, Text, StyleSheet } from 'react-native';
import { useState, useEffect } from 'react';

export function UserProfile({ userId }: { userId: string }) {
  const [user, setUser] = useState<User | null>(null);
  
  useEffect(() => {
    fetchUser(userId).then(setUser);
  }, [userId]);
  
  if (!user) return <Text>Loading...</text>;
  
  return (
    <View style={styles.container}>
      <Text style={styles.name}>{user.name}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { padding: 16 },
  name: { fontSize: 20, fontWeight: 'bold' },
});
```

### Performance Optimization with memo
```tsx
import { memo } from 'react';

export const HeavyComponent = memo(function HeavyComponent({ data }: Props) {
  // Expensive rendering logic
  return <View>{/* ... */}</View>;
});
```

---

## Expo Router Navigation

### Basic Navigation
```tsx
// app/index.tsx
import { Link } from 'expo-router';
import { View, Text } from 'react-native';

export default function Home() {
  return (
    <View>
      <Link href="/profile">Go to Profile</Link>
    </View>
  );
}
```

### Programmatic Navigation
```tsx
import { router } from 'expo-router';

function handleLogin() {
  // Perform login
  router.replace('/dashboard'); // No back button
}
```

---

## Animations with Reanimated 3

### Shared Values
```tsx
import Animated, { useSharedValue, withSpring } from 'react-native-reanimated';
import { Pressable} from 'react-native';

export function AnimatedButton() {
  const scale = useSharedValue(1);
  
  const handlePressIn = () => {
    scale.value = withSpring(0.95);
  };
  
  const handlePressOut = () => {
    scale.value = withSpring(1);
  };
  
  return (
    <Pressable onPressIn={handlePressIn} onPressOut={handlePressOut}>
      <Animated.View style={{ transform: [{ scale }] }}>
        <Text>Press me</Text>
      </Animated.View>
    </Pressable>
  );
}
```

---

## Safe Area Handling

```tsx
import { SafeAreaView } from 'react-native-safe-area-context';

export default function Screen() {
  return (
    <SafeAreaView style={{ flex: 1 }}>
      {/* Content automatically respects notches and status bars */}
    </SafeAreaView>
  );
}
```

---

## Platform-Specific Code

### Using Platform API
```tsx
import { Platform, StyleSheet } from 'react-native';

const styles = StyleSheet.create({
  container: {
    padding: Platform.select({
      ios: 20,
      android: 16,
      default: 16,
    }),
  },
});
```

### Separate Files
```
components/
‚îú‚îÄ‚îÄ Button.ios.tsx
‚îú‚îÄ‚îÄ Button.android.tsx
‚îî‚îÄ‚îÄ Button.tsx       // Fallback
```

---

## Telegram WebApp Integration

### Initialization
```tsx
// app/_layout.tsx
import { useEffect } from 'react';
import { Platform } from 'react-native';

export default function RootLayout() {
  useEffect(() => {
    if (Platform.OS === 'web' && typeof window !== 'undefined') {
      window.Telegram?.WebApp?.ready();
      window.Telegram?.WebApp?.expand();
    }
  }, []);
  
  return {/* ... */};
}
```

### Accessing User Data
```tsx
import { useState, useEffect } from 'react';

export function useTelegramUser() {
  const [user, setUser] = useState<TelegramUser | null>(null);
  
  useEffect(() => {
    if (typeof window !== 'undefined' && window.Telegram?.WebApp) {
      const tgUser = window.Telegram.WebApp.initDataUnsafe?.user;
      if (tgUser) setUser(tgUser);
    }
  }, []);
  
  return user;
}
```

---

## Styling Best Practices

### Use StyleSheet.create
```tsx
// ‚úÖ Good: Optimized, validated at runtime
const styles = StyleSheet.create({
  button: {
    backgroundColor: '#007AFF',
    paddingVertical: 12,
    borderRadius: 8,
  },
});

// ‚ùå Avoid: Inline styles create new objects on every render
<View style={{ backgroundColor: 'red' }} />
```

### Theme Support
```tsx
import { useColorScheme } from 'react-native';

export function ThemedView({ children }) {
  const colorScheme = useColorScheme();
  
  const backgroundColor = colorScheme === 'dark' ? '#1C1C1E' : '#FFFFFF';
  
  return <View style={{ backgroundColor }}>{children}</View>;
}
```

---

## Testing

### Component Testing
```tsx
import { render, screen } from '@testing-library/react-native';
import { UserProfile } from './UserProfile';

test('renders user name', () => {
  render(<UserProfile userId="123" />);
  expect(screen.getByText('John Doe')).toBeTruthy();
});
```

---

## Common Pitfalls to Avoid

### ‚ùå Don't use Dimensions API directly (use hooks)
```tsx
// ‚ùå Bad: Static, doesn't update on rotation
import { Dimensions } from 'react-native';
const width = Dimensions.get('window').width;

// ‚úÖ Good: Reactive
import { useWindowDimensions } from 'react-native';
const { width } = useWindowDimensions();
```

### ‚ùå Don't forget keys in lists
```tsx
<FlatList
  data={items}
  renderItem={({ item }) => <Item {...item} />}
  keyExtractor={(item) => item.id} // Always provide key
/>
```

---

## When to Apply This Rule
- ‚úÖ React Native or Expo project detected
- ‚úÖ Building cross-platform mobile app
- ‚úÖ Telegram Mini App with native mobile feel
- ‚ùå Web-only Next.js project (use typescript-nextjs.md)
t *cascade08tu*cascade08uv *cascade08vá*cascade08áà *cascade08àä*cascade08äã *cascade08ãå*cascade08åç *cascade08çê*cascade08êë *cascade08ëó*cascade08óò *cascade08ò¢*cascade08¢£ *cascade08£¶*cascade08¶ß *cascade08ß´*cascade08´¨ *cascade08¨≥*cascade08≥¥ *cascade08¥π*cascade08πª *cascade08ª¿*cascade08¿¡ *cascade08¡ƒ*cascade08ƒ≈ *cascade08≈∆*cascade08∆« *cascade08«À*cascade08ÀÃ *cascade08ÃŒ*cascade08Œœ *cascade08œŸ*cascade08Ÿ⁄ *cascade08⁄ﬂ*cascade08ﬂ‚ *cascade08‚„*cascade08„‰ *cascade08‰Â*cascade08ÂÈ *cascade08ÈÌ*cascade08ÌÓ *cascade08ÓÚ*cascade08ÚÛ *cascade08Ûı*cascade08ıˆ *cascade08ˆÅ*cascade08ÅÇ *cascade08Çä*cascade08äã *cascade08ãò*cascade08òô *cascade08ô®*cascade08®´ *cascade08´∫*cascade08∫ª *cascade08ªº*cascade08ºæ *cascade08æ÷*cascade08÷◊ *cascade08◊Ô*cascade08ÔÒ *cascade08Òò*cascade08òô *cascade08ôû*cascade08ûü *cascade08ü§*cascade08§• *cascade08•¨*cascade08¨≠ *cascade08≠Ø*cascade08Ø± *cascade08±∂*cascade08∂∑ *cascade08∑π*cascade08πº *cascade08º√*cascade08√ƒ *cascade08ƒŒ*cascade08Œœ *cascade08œ–*cascade08–— *cascade08—Ê*cascade08ÊÈ *cascade08Èı*cascade08ıˆ *cascade08ˆ†*cascade08†£ *cascade08£•*cascade08•¶ *cascade08¶Ø*cascade08Ø∞ *cascade08∞˙*cascade08˙˚ *cascade08˚˛*cascade08˛Å *cascade08Åò*cascade08òö *cascade08öù*cascade08ùû *cascade08û¨*cascade08¨≠ *cascade08≠∏*cascade08∏π *cascade08πæ*cascade08æø *cascade08ø¡*cascade08¡≈ *cascade08≈–*cascade08–— *cascade08—‹*cascade08‹› *cascade08›˙*cascade08˙˝ *cascade08˝É*cascade08ÉÑ *cascade08Ñã*cascade08ãå *cascade08åì*cascade08ìî *cascade08îñ*cascade08ñó *cascade08óû*cascade08ûü *cascade08ü¶*cascade08¶ß *cascade08ßƒ*cascade08ƒ≈ *cascade08≈’*cascade08’÷ *cascade08÷‡*cascade08‡‚ *cascade08‚Á*cascade08Áô	 *cascade08ô		*cascade08	∑
 *cascade08∑
∏
*cascade08∏
ˆ
 *cascade08ˆ
˜
*cascade08˜
» *cascade08»…*cascade08…æ: *cascade0827file:///Users/user/.gemini/rules/stacks/react-native.md