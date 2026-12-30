import L2MManageLogo from '@/assets/images/l2m-manage-logo.svg';
import SmallLogo from '@/assets/images/l2m-manage-mark.svg';
import useUserSettings from '@/hooks/use-user-settings';
import { getL2MManagePlugin } from '@/plugins';

const useLogo = () => {
  const { isDarkTheme, userSettings } = useUserSettings();

  const enterprisePlugin = getL2MManagePlugin();
  const resolved =
    enterprisePlugin?.branding?.resolveLogos?.(userSettings, isDarkTheme) ?? {};

  return {
    sidebarLogo: resolved.sidebarLogo || L2MManageLogo,
    miniLogo: resolved.miniLogo || SmallLogo
  };
};

export { useLogo };

/* Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. */
