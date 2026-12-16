// Core CAUI Primitives (Svelte 5 Runes)
export { default as Button } from './Button.svelte';
export { default as Badge } from './Badge.svelte';
export { default as Card } from './Card.svelte';
export { default as Input } from './Input.svelte';
export { default as Table } from './Table.svelte';
export { default as Modal } from './Modal.svelte';
export { default as Alert } from './Alert.svelte';
export { default as Sidebar } from './Sidebar.svelte';
export { default as SidebarItem } from './SidebarItem.svelte';
export { default as Icon } from './Icon.svelte';
export { default as LanguageSwitcher } from './LanguageSwitcher.svelte';
export { default as ThemeSwitcher } from './ThemeSwitcher.svelte';
export { default as FramelessHeader } from './FramelessHeader.svelte';
export { default as SplitPane } from './SplitPane.svelte';
export { default as CommandPalette } from './CommandPalette.svelte';
export { default as TelemetryCard } from './TelemetryCard.svelte';
export { default as StatCard } from './StatCard.svelte';
export { default as BarChart, type BarDatum } from './BarChart.svelte';

// Extended Primitives
export { default as Avatar } from './Avatar.svelte';
export { default as AvatarGroup } from './AvatarGroup.svelte';
export { default as Tooltip } from './Tooltip.svelte';
export { default as DropdownMenu } from './DropdownMenu.svelte';
export { default as ContextMenu } from './ContextMenu.svelte';
export { default as Tabs } from './Tabs.svelte';
export { default as SegmentedControl } from './SegmentedControl.svelte';
export { default as Switch } from './Switch.svelte';
export { default as Checkbox } from './Checkbox.svelte';
export { default as RadioGroup } from './RadioGroup.svelte';
export { default as Slider } from './Slider.svelte';
export { default as RangeSlider } from './RangeSlider.svelte';
export { default as Drawer } from './Drawer.svelte';
export { default as Accordion } from './Accordion.svelte';
export { default as Collapsible } from './Collapsible.svelte';
export { default as Popover } from './Popover.svelte';
export { default as HoverCard } from './HoverCard.svelte';
export { default as Kbd } from './Kbd.svelte';
export { default as Breadcrumb } from './Breadcrumb.svelte';
export { default as ProgressBar } from './ProgressBar.svelte';
export { default as CircularProgress } from './CircularProgress.svelte';
export { default as Skeleton } from './Skeleton.svelte';
export { default as Toast } from './Toast.svelte';
export { toast } from './toast.svelte.js';
export { default as PinInput } from './PinInput.svelte';
export { default as Textarea } from './Textarea.svelte';
export { default as Select } from './Select.svelte';
export { default as Combobox } from './Combobox.svelte';
export { default as TreeView } from './TreeView.svelte';
export { default as Separator } from './Separator.svelte';
export { default as ColorPicker } from './ColorPicker.svelte';

// Phase 5 — New Components
export { default as Calendar } from './Calendar.svelte';
export { default as Carousel } from './Carousel.svelte';
export { default as DatePicker } from './DatePicker.svelte';
export { default as DateRangePicker } from './DateRangePicker.svelte';
export { default as DateTimePicker } from './DateTimePicker.svelte';
export { default as FileUpload } from './FileUpload.svelte';
export { default as MentionInput } from './MentionInput.svelte';
export { default as NumberInput } from './NumberInput.svelte';
export { default as Resizable } from './Resizable.svelte';
export { default as Stepper } from './Stepper.svelte';

// CATerm visual effects — generalized reusable components
export { default as AnimatedBackground } from './AnimatedBackground.svelte';
export { default as AmbientOverlay } from './AmbientOverlay.svelte';
export { default as AnimatedAvatar } from './AnimatedAvatar.svelte';
export { default as MobileBottomNav } from './MobileBottomNav.svelte';
export { default as OsIcon } from './OsIcon.svelte';
export { default as SearchInput } from './SearchInput.svelte';
export { default as EntityCard } from './EntityCard.svelte';
export { default as GridFlowBackground } from './GridFlowBackground.svelte';
export { default as TotpBadge } from './TotpBadge.svelte';

// CATerm gap-list components (v1.2.0)
export { default as NotificationCenter } from './NotificationCenter.svelte';
export { default as FeedbackModal } from './FeedbackModal.svelte';
export { default as AboutModal } from './AboutModal.svelte';
export { default as Pagination } from './Pagination.svelte';
export { default as AvatarPicker } from './AvatarPicker.svelte';
export { default as ProfileAvatar } from './ProfileAvatar.svelte';
export { default as ProfileMenu } from './ProfileMenu.svelte';
export { default as BottomNav } from './BottomNav.svelte';
export { default as AllMenusSheet } from './AllMenusSheet.svelte';
export { default as ProGate } from './ProGate.svelte';
export { default as ProBadge } from './ProBadge.svelte';
export { default as AmbientGlow } from './AmbientGlow.svelte';
export { default as HeaderQuickControls } from './HeaderQuickControls.svelte';
export { default as FloatingAiAssistant } from './FloatingAiAssistant.svelte';
export { default as PageContainer } from './PageContainer.svelte';
export { default as SponsorWall } from './SponsorWall.svelte';

// CAFramework / Sovereign UI components
export { default as EmptyState } from './EmptyState.svelte';
export { default as LoadingState } from './LoadingState.svelte';
export { default as ErrorState } from './ErrorState.svelte';
export { default as TitleBar } from './TitleBar.svelte';
export { default as WindowControls } from './WindowControls.svelte';
export { default as PaneHeader } from './PaneHeader.svelte';
export { default as GlobalSplitControls, type GlobalSplitLayout } from './GlobalSplitControls.svelte';
export { default as DualSplitViewport, type ViewportGroup } from './DualSplitViewport.svelte';
export { default as TabGroupStrip, type TabGroupItem } from './TabGroupStrip.svelte';
export { default as AiNavTabs, type AiNavTabItem } from './AiNavTabs.svelte';
export { default as UpdateToast } from './UpdateToast.svelte';
export { default as WorkspaceMenu, type WorkspaceItem } from './WorkspaceMenu.svelte';
export { default as FeedbackWidget } from './FeedbackWidget.svelte';
export { default as CrashReportModal, type CrashReportData } from './CrashReportModal.svelte';
export { default as AmbientSettingsCard, type AmbientPreset } from './AmbientSettingsCard.svelte';

// Navigation / menu types
export type { MobileNavItem } from './MobileBottomNav.svelte';
export type { MenuGroup } from './AllMenusSheet.svelte';
export type { IconName } from './Icon.svelte';
