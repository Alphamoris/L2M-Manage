import L2MManageLogo from '@/assets/images/l2m-manage-logo.svg';
import { useLogo } from '@/hooks/use-logo';
import React from 'react';

const LogoIcon: React.FC = () => {
  const { sidebarLogo } = useLogo();

  return (
    <img
      src={sidebarLogo}
      alt="logo"
      className={
        sidebarLogo === L2MManageLogo
          ? 'sider-brand-logo sider-brand-logo-full sider-brand-logo-padded'
          : 'sider-brand-logo sider-brand-logo-full'
      }
    />
  );
};

const SLogoIcon: React.FC = () => {
  const { miniLogo } = useLogo();

  return (
    <img
      src={miniLogo}
      alt="logo"
      className="sider-brand-logo sider-brand-logo-mini"
    />
  );
};

export { LogoIcon, SLogoIcon };

/* Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. */
