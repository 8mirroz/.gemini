# React Native Expert Rules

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
├── (tabs)/                # Tab navigator
│   ├── index.tsx          # Home tab
│   ├── profile.tsx
│   └── _layout.tsx        # Tab layout
├── modal.tsx              # Modal route
├── _layout.tsx            # Root layout
components/
├── ui/                    # Reusable UI primitives
│   ├── Button.tsx
│   └── Card.tsx
lib/
├── hooks/                 # Custom hooks
├── utils/                 # Helper functions
└── types.ts               # TypeScript types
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
├── Button.ios.tsx
├── Button.android.tsx
└── Button.tsx       // Fallback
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
// ✅ Good: Optimized, validated at runtime
const styles = StyleSheet.create({
  button: {
    backgroundColor: '#007AFF',
    paddingVertical: 12,
    borderRadius: 8,
  },
});

// ❌ Avoid: Inline styles create new objects on every render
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

### ❌ Don't use Dimensions API directly (use hooks)
```tsx
// ❌ Bad: Static, doesn't update on rotation
import { Dimensions } from 'react-native';
const width = Dimensions.get('window').width;

// ✅ Good: Reactive
import { useWindowDimensions } from 'react-native';
const { width } = useWindowDimensions();
```

### ❌ Don't forget keys in lists
```tsx
<FlatList
  data={items}
  renderItem={({ item }) => <Item {...item} />}
  keyExtractor={(item) => item.id} // Always provide key
/>
```

---

## When to Apply This Rule
- ✅ React Native or Expo project detected
- ✅ Building cross-platform mobile app
- ✅ Telegram Mini App with native mobile feel
- ❌ Web-only Next.js project (use typescript-nextjs.md)
