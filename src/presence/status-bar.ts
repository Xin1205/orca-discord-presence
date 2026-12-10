/**
 * Pure renderer for the Orca status bar item.
 *
 * Why: the item mirrors the Discord card, so it reads only what the privacy
 * gate already produced (`lastActivity.details`) and never a workspace name or
 * branch directly.
 *
 * @module presence/status-bar
 * @author Jonathan Marien
 * @date 2026-11-06
 */

import type { CanonicalAgentState } from './agent-state'
import type { PresenceStatus } from './controller'
import type { PresenceSettings } from './settings'

/** Fields sent to the host `statusBar.update` method. */
export type StatusBarPatch = {
  id: 'presence'
  text: string
  icon: 'bot' | 'warning'
  tone: 'neutral' | 'accent' | 'success' | 'warning' | 'danger'
  tooltip: string
  visible: boolean
}

/** Inputs for {@link renderStatusBar}. */
export type StatusBarInput = {
  status: PresenceStatus
  settings: PresenceSettings
  agentState?: CanonicalAgentState
  agentCount: number
  elapsedStartMs?: number
  nowMs: number
}

const AGENT_TEXT: Record<Exclude<CanonicalAgentState, 'idle'>, { text: string; tone: StatusBarPatch['tone'] }> = {
  working: { text: '工作中', tone: 'accent' },
  blocked: { text: '卡住', tone: 'danger' },
  waiting: { text: '等你', tone: 'warning' },
  done: { text: '完成', tone: 'success' }
}

/**
 * Format a duration as `<1m`, `14m` or `2h 14m`.
 *
 * @param ms - Duration in milliseconds.
 * @returns Short human label.
 */
export function formatDuration(ms: number): string {
  const minutes = Math.floor(Math.max(0, ms) / 60_000)
  if (minutes < 1) {
    return '<1m'
  }
  return minutes < 60 ? `${minutes}m` : `${Math.floor(minutes / 60)}h ${minutes % 60}m`
}

/**
 * Render the status bar item for the current presence state.
 *
 * @param input - Status, settings, agent summary and clock.
 * @returns The {@link StatusBarPatch} to send when it differs from the last one.
 */
export function renderStatusBar({
  status,
  settings,
  agentState,
  agentCount,
  elapsedStartMs,
  nowMs
}: StatusBarInput): StatusBarPatch {
  const visible = settings.showStatusBar
  const click = '按一下顯示或隱藏面板。'
  if (!status.enabled || status.heldClear || settings.detailLevel === 'off') {
    return {
      id: 'presence',
      text: 'Discord 關閉',
      icon: 'bot',
      tone: 'neutral',
      tooltip: `Discord：已關閉。${click}`,
      visible
    }
  }
  // Why: `sink` is the last successful route; a failing companion or failing
  // local sends are not a live connection.
  const notConnected =
    status.localFailing || (!status.connected && (status.sink !== 'bridge' || status.bridgeFailing))
  const agent = settings.showAgentState && agentState && agentState !== 'idle' ? AGENT_TEXT[agentState] : undefined
  const count = settings.showAgentCount && agentCount > 1 ? ` · ${agentCount}` : ''
  const parts = [status.lastActivity?.details]
  if (typeof elapsedStartMs === 'number' && settings.showElapsed) {
    parts.push(formatDuration(nowMs - elapsedStartMs))
  }
  parts.push(notConnected ? '未連線' : `已連線（${status.sink === 'bridge' ? '遠端橋接' : '本機'}）`)
  return {
    id: 'presence',
    text: notConnected || !agent ? 'Discord' : `${agent.text}${count}`,
    icon: notConnected ? 'warning' : 'bot',
    tone: notConnected ? 'warning' : (agent?.tone ?? 'neutral'),
    tooltip: `Discord：${parts.filter(Boolean).join(' · ')}。${click}`,
    visible
  }
}
