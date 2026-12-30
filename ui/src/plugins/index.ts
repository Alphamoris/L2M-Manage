import { L2MManagePluginManager } from './manager';
import { AppPlugin, AppPluginContext } from './types';

/**
 * Hook to access the enterprise plugin instance
 */
export const getL2MManagePlugin = (): AppPlugin | undefined => {
  return L2MManagePluginManager.get('enterprise');
};

/**
 * Hook to access a plugin by its name
 */
export const getPlugin = (name: string): AppPlugin | undefined => {
  return L2MManagePluginManager.get(name);
};

/**
 * Hook to check if a plugin is registered
 */
export const hasPlugin = (name: string): boolean => {
  return L2MManagePluginManager.has(name);
};

/** Keep setup and recovery screens free of protected business requests. */
export const canInitializeConsole = async (
  request: AppPluginContext['request']
): Promise<boolean> => {
  const check = getL2MManagePlugin()?.canInitializeConsole;
  if (!check) return true;
  try {
    return (await check({ request })) === true;
  } catch {
    return false;
  }
};

/* Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. */
