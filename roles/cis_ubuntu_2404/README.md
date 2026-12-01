<!-- DOCSIBLE START -->

# 📃 Role overview

## cis_ubuntu_2404



Description: System hardening tasks for security

| Field                | Value           |
|--------------------- |-----------------|
| Readme update        | 2026/01/22 |








### Defaults

**These are static variables with lower priority**

#### File: defaults/main.yml

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [cis_ubuntu_2404_level](defaults/main.yml#L9)   | int | `1` |    
| [cis_ubuntu_2404_profile](defaults/main.yml#L15)   | str | `auto` |    
| [cis_ubuntu_2404_reboot](defaults/main.yml#L19)   | bool | `False` |    
| [cis_ubuntu_2404_cli_banner_text](defaults/main.yml#L22)   | str | `<multiline value: literal>` |    
| [cis_ubuntu_2404_gui_banner_text](defaults/main.yml#L38)   | str | `<multiline value: literal>` |    
| [cis_ubuntu_2404_dedicated_disk_partitions](defaults/main.yml#L73)   | bool | `False` |    
| [cis_ubuntu_2404_dedicated_disk_vgname](defaults/main.yml#L83)   | str | `vg_hardening` |    
| [cis_ubuntu_2404_dedicated_disk_tmp_type](defaults/main.yml#L86)   | str | `ext4` |    
| [cis_ubuntu_2404_dedicated_disk_tmp_size](defaults/main.yml#L87)   | str | `4G` |    
| [cis_ubuntu_2404_dedicated_disk_home_type](defaults/main.yml#L90)   | str | `ext4` |    
| [cis_ubuntu_2404_dedicated_disk_home_size](defaults/main.yml#L91)   | str | `2G` |    
| [cis_ubuntu_2404_dedicated_disk_var_type](defaults/main.yml#L94)   | str | `ext4` |    
| [cis_ubuntu_2404_dedicated_disk_var_size](defaults/main.yml#L95)   | str | `8G` |    
| [cis_ubuntu_2404_dedicated_disk_var_tmp_type](defaults/main.yml#L98)   | str | `ext4` |    
| [cis_ubuntu_2404_dedicated_disk_var_tmp_size](defaults/main.yml#L99)   | str | `2G` |    
| [cis_ubuntu_2404_dedicated_disk_var_log_type](defaults/main.yml#L102)   | str | `ext4` |    
| [cis_ubuntu_2404_dedicated_disk_var_log_size](defaults/main.yml#L103)   | str | `4G` |    
| [cis_ubuntu_2404_dedicated_disk_var_log_audit_type](defaults/main.yml#L106)   | str | `ext4` |    
| [cis_ubuntu_2404_dedicated_disk_var_log_audit_size](defaults/main.yml#L107)   | str | `4G` |    
| [cis_ubuntu_2404_rule_1_1_1_1_enabled](defaults/main.yml#L119)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_2_enabled](defaults/main.yml#L122)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_3_enabled](defaults/main.yml#L125)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_4_enabled](defaults/main.yml#L128)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_5_enabled](defaults/main.yml#L131)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_6_enabled](defaults/main.yml#L134)   | bool | `False` |    
| [cis_ubuntu_2404_rule_1_1_1_7_enabled](defaults/main.yml#L137)   | bool | `False` |    
| [cis_ubuntu_2404_rule_1_1_1_8_enabled](defaults/main.yml#L140)   | bool | `False` |    
| [cis_ubuntu_2404_rule_1_1_1_9_enabled](defaults/main.yml#L143)   | str | `{{ true if (__cis_ubuntu_2404_profile == 'server') or (__cis_ubuntu_2404_profile == 'workstation' and cis_ubuntu_2404_level == 2) else false }}` |    
| [cis_ubuntu_2404_rule_1_1_1_10_afs_enabled](defaults/main.yml#L148)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_ceph_enabled](defaults/main.yml#L149)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_exfat_enabled](defaults/main.yml#L150)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_ext_enabled](defaults/main.yml#L151)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_fat_enabled](defaults/main.yml#L152)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_fscache_enabled](defaults/main.yml#L153)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_fuse_enabled](defaults/main.yml#L154)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_gfs2_enabled](defaults/main.yml#L155)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_nfs_enabled](defaults/main.yml#L156)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_nfsd_enabled](defaults/main.yml#L157)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_1_10_smbfs_common_enabled](defaults/main.yml#L158)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_1_1_enabled](defaults/main.yml#L165)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_1_2_enabled](defaults/main.yml#L168)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_1_3_enabled](defaults/main.yml#L171)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_1_4_enabled](defaults/main.yml#L174)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_2_1_enabled](defaults/main.yml#L179)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_2_2_enabled](defaults/main.yml#L182)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_2_3_enabled](defaults/main.yml#L185)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_2_4_enabled](defaults/main.yml#L188)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_3_1_enabled](defaults/main.yml#L193)   | str | `{{ true if cis_ubuntu_2404_dedicated_disk_partitions ¦ bool or cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_1_1_2_3_2_enabled](defaults/main.yml#L196)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_3_3_enabled](defaults/main.yml#L199)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_4_1_enabled](defaults/main.yml#L204)   | str | `{{ true if cis_ubuntu_2404_dedicated_disk_partitions ¦ bool or cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_1_1_2_4_2_enabled](defaults/main.yml#L207)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_4_3_enabled](defaults/main.yml#L210)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_5_1_enabled](defaults/main.yml#L215)   | str | `{{ true if cis_ubuntu_2404_dedicated_disk_partitions ¦ bool or cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_1_1_2_5_2_enabled](defaults/main.yml#L218)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_5_3_enabled](defaults/main.yml#L221)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_5_4_enabled](defaults/main.yml#L224)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_6_1_enabled](defaults/main.yml#L229)   | str | `{{ true if cis_ubuntu_2404_dedicated_disk_partitions ¦ bool or cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_1_1_2_6_2_enabled](defaults/main.yml#L232)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_6_3_enabled](defaults/main.yml#L235)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_6_4_enabled](defaults/main.yml#L238)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_7_1_enabled](defaults/main.yml#L243)   | str | `{{ true if cis_ubuntu_2404_dedicated_disk_partitions ¦ bool or cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_1_1_2_7_2_enabled](defaults/main.yml#L246)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_7_3_enabled](defaults/main.yml#L249)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_1_2_7_4_enabled](defaults/main.yml#L252)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_2_1_1_enabled](defaults/main.yml#L261)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_2_1_2_enabled](defaults/main.yml#L264)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_2_2_1_enabled](defaults/main.yml#L270)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_3_1_1_enabled](defaults/main.yml#L279)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_3_1_2_enabled](defaults/main.yml#L282)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_3_1_3_enabled](defaults/main.yml#L285)   | str | `{{ true if cis_ubuntu_2404_level == 1 else false }}` |    
| [cis_ubuntu_2404_rule_1_3_1_3_mode](defaults/main.yml#L286)   | str | `complain` |    
| [cis_ubuntu_2404_rule_1_3_1_4_enabled](defaults/main.yml#L289)   | str | `{{ true if cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_1_4_1_enabled](defaults/main.yml#L314)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_4_1_password_user](defaults/main.yml#L315)   | str | `root` |    
| [cis_ubuntu_2404_rule_1_4_1_password_hash](defaults/main.yml#L316)   | str | `grub.pbkdf2.sha512.600000.XXX` |    
| [cis_ubuntu_2404_rule_1_4_1_password_unrestricted_boot](defaults/main.yml#L317)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_4_2_enabled](defaults/main.yml#L320)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_5_1_enabled](defaults/main.yml#L326)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_5_2_enabled](defaults/main.yml#L329)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_5_2_scope](defaults/main.yml#L334)   | int | `1` |    
| [cis_ubuntu_2404_rule_1_5_3_enabled](defaults/main.yml#L337)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_5_4_enabled](defaults/main.yml#L340)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_5_5_enabled](defaults/main.yml#L343)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_6_1_enabled](defaults/main.yml#L349)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_6_2_enabled](defaults/main.yml#L352)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_6_3_enabled](defaults/main.yml#L355)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_6_4_enabled](defaults/main.yml#L358)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_6_5_enabled](defaults/main.yml#L361)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_6_6_enabled](defaults/main.yml#L364)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_7_1_enabled](defaults/main.yml#L370)   | str | `{{ true if __cis_ubuntu_2404_profile == 'server' and cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_1_7_2_enabled](defaults/main.yml#L373)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_7_3_enabled](defaults/main.yml#L376)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_7_4_enabled](defaults/main.yml#L379)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_7_5_enabled](defaults/main.yml#L382)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_7_6_enabled](defaults/main.yml#L385)   | str | `{{ true if (__cis_ubuntu_2404_profile == 'server') or (__cis_ubuntu_2404_profile == 'workstation' and cis_ubuntu_2404_level == 2) else false }}` |    
| [cis_ubuntu_2404_rule_1_7_7_enabled](defaults/main.yml#L390)   | str | `{{ true if (__cis_ubuntu_2404_profile == 'server') or (__cis_ubuntu_2404_profile == 'workstation' and cis_ubuntu_2404_level == 2) else false }}` |    
| [cis_ubuntu_2404_rule_1_7_8_enabled](defaults/main.yml#L395)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_7_9_enabled](defaults/main.yml#L398)   | bool | `True` |    
| [cis_ubuntu_2404_rule_1_7_10_enabled](defaults/main.yml#L401)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_1_enabled](defaults/main.yml#L410)   | str | `{{ true if (__cis_ubuntu_2404_profile == 'server') or (__cis_ubuntu_2404_profile == 'workstation' and cis_ubuntu_2404_level == 2) else false }}` |    
| [cis_ubuntu_2404_rule_2_1_2_enabled](defaults/main.yml#L415)   | str | `{{ true if (__cis_ubuntu_2404_profile == 'server') or (__cis_ubuntu_2404_profile == 'workstation' and cis_ubuntu_2404_level == 2) else false }}` |    
| [cis_ubuntu_2404_rule_2_1_3_enabled](defaults/main.yml#L420)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_4_enabled](defaults/main.yml#L423)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_5_enabled](defaults/main.yml#L426)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_6_enabled](defaults/main.yml#L429)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_7_enabled](defaults/main.yml#L432)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_8_enabled](defaults/main.yml#L435)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_9_enabled](defaults/main.yml#L438)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_10_enabled](defaults/main.yml#L441)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_11_enabled](defaults/main.yml#L444)   | str | `{{ true if (__cis_ubuntu_2404_profile == 'server') or (__cis_ubuntu_2404_profile == 'workstation' and cis_ubuntu_2404_level == 2) else false }}` |    
| [cis_ubuntu_2404_rule_2_1_12_enabled](defaults/main.yml#L449)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_13_enabled](defaults/main.yml#L452)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_14_enabled](defaults/main.yml#L455)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_15_enabled](defaults/main.yml#L458)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_16_enabled](defaults/main.yml#L461)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_17_enabled](defaults/main.yml#L464)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_18_enabled](defaults/main.yml#L467)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_19_enabled](defaults/main.yml#L470)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_20_enabled](defaults/main.yml#L473)   | str | `{{ true if __cis_ubuntu_2404_profile == 'server' and cis_ubuntu_2404_level == 2 else false }}` |    
| [cis_ubuntu_2404_rule_2_1_21_enabled](defaults/main.yml#L476)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_1_22_enabled](defaults/main.yml#L479)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_2_1_enabled](defaults/main.yml#L485)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_2_2_enabled](defaults/main.yml#L488)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_2_3_enabled](defaults/main.yml#L491)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_2_4_enabled](defaults/main.yml#L494)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_2_5_enabled](defaults/main.yml#L497)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_2_6_enabled](defaults/main.yml#L500)   | bool | `True` |    
| [cis_ubuntu_2404_ntp_daemon](defaults/main.yml#L506)   | str | `systemd-timesyncd` |    
| [cis_ubuntu_2404_ntp_pools](defaults/main.yml#L509)   | list | `[]` |    
| [cis_ubuntu_2404_ntp_pools.**0**](defaults/main.yml#L510)   | dict | `{}` |    
| [cis_ubuntu_2404_ntp_pools.0.**name**](defaults/main.yml#L510)   | str | `ntp.ubuntu.com` |    
| [cis_ubuntu_2404_ntp_pools.0.**options**](defaults/main.yml#L511)   | str | `iburst maxsources 4` |    
| [cis_ubuntu_2404_ntp_pools.**1**](defaults/main.yml#L512)   | dict | `{}` |    
| [cis_ubuntu_2404_ntp_pools.1.**name**](defaults/main.yml#L512)   | str | `0.ubuntu.pool.ntp.org` |    
| [cis_ubuntu_2404_ntp_pools.1.**options**](defaults/main.yml#L513)   | str | `iburst maxsources 2` |    
| [cis_ubuntu_2404_ntp_pools.**2**](defaults/main.yml#L514)   | dict | `{}` |    
| [cis_ubuntu_2404_ntp_pools.2.**name**](defaults/main.yml#L514)   | str | `1.ubuntu.pool.ntp.org` |    
| [cis_ubuntu_2404_ntp_pools.2.**options**](defaults/main.yml#L515)   | str | `iburst maxsources 2` |    
| [cis_ubuntu_2404_ntp_pools.**3**](defaults/main.yml#L516)   | dict | `{}` |    
| [cis_ubuntu_2404_ntp_pools.3.**name**](defaults/main.yml#L516)   | str | `2.ubuntu.pool.ntp.org` |    
| [cis_ubuntu_2404_ntp_pools.3.**options**](defaults/main.yml#L517)   | str | `iburst maxsources 2` |    
| [cis_ubuntu_2404_ntp_pools.**4**](defaults/main.yml#L518)   | dict | `{}` |    
| [cis_ubuntu_2404_ntp_pools.4.**name**](defaults/main.yml#L518)   | str | `3.ubuntu.pool.ntp.org` |    
| [cis_ubuntu_2404_ntp_pools.4.**options**](defaults/main.yml#L519)   | str | `iburst maxsources 2` |    
| [cis_ubuntu_2404_ntp_servers](defaults/main.yml#L522)   | list | `[]` |    
| [cis_ubuntu_2404_ntp_servers.**0**](defaults/main.yml#L523)   | dict | `{}` |    
| [cis_ubuntu_2404_ntp_servers.0.**name**](defaults/main.yml#L523)   | str | `time.google.com` |    
| [cis_ubuntu_2404_ntp_servers.0.**options**](defaults/main.yml#L524)   | str | `iburst` |    
| [cis_ubuntu_2404_rule_2_3_1_1_enabled](defaults/main.yml#L530)   | bool | `True` |    
| [cis_ubuntu_2404_rule_2_3_2_1_enabled](defaults/main.yml#L536)   | str | `{{ true if cis_ubuntu_2404_ntp_daemon == 'systemd-timesyncd' else false }}` |    
| [cis_ubuntu_2404_rule_2_3_2_2_enabled](defaults/main.yml#L539)   | str | `{{ true if cis_ubuntu_2404_ntp_daemon == 'systemd-timesyncd' else false }}` |    
| [cis_ubuntu_2404_rule_2_3_3_1_enabled](defaults/main.yml#L545)   | str | `{{ true if cis_ubuntu_2404_ntp_daemon == 'chrony' else false }}` |    
| [cis_ubuntu_2404_rule_2_3_3_2_enabled](defaults/main.yml#L548)   | str | `{{ true if cis_ubuntu_2404_ntp_daemon == 'chrony' else false }}` |    
| [cis_ubuntu_2404_rule_2_3_3_3_enabled](defaults/main.yml#L551)   | str | `{{ true if cis_ubuntu_2404_ntp_daemon == 'chrony' else false }}` |    


### Vars

**These are variables with higher priority**
#### File: vars/main.yml

| Var          | Type         | Value       |
|--------------|--------------|-------------|
| [__cis_ubuntu_2404_profile](vars/main.yml#L2)   | str | `<multiline value: folded_strip>` |    
| [__cis_ubuntu_2404_ntp_addrs](vars/main.yml#L14)   | str | `{{ (cis_ubuntu_2404_ntp_pools + cis_ubuntu_2404_ntp_servers) ¦ map(attribute='name') ¦ join(' ') }}` |    
| [cis_ubuntu_2404_kernel_modules](vars/main.yml#L16)   | list | `[]` |    
| [cis_ubuntu_2404_kernel_modules.**0**](vars/main.yml#L17)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.0.**name**](vars/main.yml#L17)   | str | `cramfs` |    
| [cis_ubuntu_2404_kernel_modules.0.**rule**](vars/main.yml#L18)   | str | `1_1_1_1` |    
| [cis_ubuntu_2404_kernel_modules.**1**](vars/main.yml#L19)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.1.**name**](vars/main.yml#L19)   | str | `freevxfs` |    
| [cis_ubuntu_2404_kernel_modules.1.**rule**](vars/main.yml#L20)   | str | `1_1_1_2` |    
| [cis_ubuntu_2404_kernel_modules.**2**](vars/main.yml#L21)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.2.**name**](vars/main.yml#L21)   | str | `hfs` |    
| [cis_ubuntu_2404_kernel_modules.2.**rule**](vars/main.yml#L22)   | str | `1_1_1_3` |    
| [cis_ubuntu_2404_kernel_modules.**3**](vars/main.yml#L23)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.3.**name**](vars/main.yml#L23)   | str | `hfsplus` |    
| [cis_ubuntu_2404_kernel_modules.3.**rule**](vars/main.yml#L24)   | str | `1_1_1_4` |    
| [cis_ubuntu_2404_kernel_modules.**4**](vars/main.yml#L25)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.4.**name**](vars/main.yml#L25)   | str | `jffs2` |    
| [cis_ubuntu_2404_kernel_modules.4.**rule**](vars/main.yml#L26)   | str | `1_1_1_5` |    
| [cis_ubuntu_2404_kernel_modules.**5**](vars/main.yml#L27)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.5.**name**](vars/main.yml#L27)   | str | `overlayfs` |    
| [cis_ubuntu_2404_kernel_modules.5.**rule**](vars/main.yml#L28)   | str | `1_1_1_6` |    
| [cis_ubuntu_2404_kernel_modules.**6**](vars/main.yml#L29)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.6.**name**](vars/main.yml#L29)   | str | `squashfs` |    
| [cis_ubuntu_2404_kernel_modules.6.**rule**](vars/main.yml#L30)   | str | `1_1_1_7` |    
| [cis_ubuntu_2404_kernel_modules.**7**](vars/main.yml#L31)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.7.**name**](vars/main.yml#L31)   | str | `udf` |    
| [cis_ubuntu_2404_kernel_modules.7.**rule**](vars/main.yml#L32)   | str | `1_1_1_8` |    
| [cis_ubuntu_2404_kernel_modules.**8**](vars/main.yml#L33)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.8.**name**](vars/main.yml#L33)   | str | `usb-storage` |    
| [cis_ubuntu_2404_kernel_modules.8.**rule**](vars/main.yml#L34)   | str | `1_1_1_9` |    
| [cis_ubuntu_2404_kernel_modules.**9**](vars/main.yml#L35)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.9.**name**](vars/main.yml#L35)   | str | `afs` |    
| [cis_ubuntu_2404_kernel_modules.9.**rule**](vars/main.yml#L36)   | str | `1_1_1_10_afs` |    
| [cis_ubuntu_2404_kernel_modules.**10**](vars/main.yml#L37)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.10.**name**](vars/main.yml#L37)   | str | `ceph` |    
| [cis_ubuntu_2404_kernel_modules.10.**rule**](vars/main.yml#L38)   | str | `1_1_1_10_ceph` |    
| [cis_ubuntu_2404_kernel_modules.**11**](vars/main.yml#L39)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.11.**name**](vars/main.yml#L39)   | str | `exfat` |    
| [cis_ubuntu_2404_kernel_modules.11.**rule**](vars/main.yml#L40)   | str | `1_1_1_10_exfat` |    
| [cis_ubuntu_2404_kernel_modules.**12**](vars/main.yml#L41)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.12.**name**](vars/main.yml#L41)   | str | `ext` |    
| [cis_ubuntu_2404_kernel_modules.12.**rule**](vars/main.yml#L42)   | str | `1_1_1_10_ext` |    
| [cis_ubuntu_2404_kernel_modules.**13**](vars/main.yml#L43)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.13.**name**](vars/main.yml#L43)   | str | `fat` |    
| [cis_ubuntu_2404_kernel_modules.13.**rule**](vars/main.yml#L44)   | str | `1_1_1_10_fat` |    
| [cis_ubuntu_2404_kernel_modules.**14**](vars/main.yml#L45)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.14.**name**](vars/main.yml#L45)   | str | `fscache` |    
| [cis_ubuntu_2404_kernel_modules.14.**rule**](vars/main.yml#L46)   | str | `1_1_1_10_fscache` |    
| [cis_ubuntu_2404_kernel_modules.**15**](vars/main.yml#L47)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.15.**name**](vars/main.yml#L47)   | str | `fuse` |    
| [cis_ubuntu_2404_kernel_modules.15.**rule**](vars/main.yml#L48)   | str | `1_1_1_10_fuse` |    
| [cis_ubuntu_2404_kernel_modules.**16**](vars/main.yml#L49)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.16.**name**](vars/main.yml#L49)   | str | `gfs2` |    
| [cis_ubuntu_2404_kernel_modules.16.**rule**](vars/main.yml#L50)   | str | `1_1_1_10_gfs2` |    
| [cis_ubuntu_2404_kernel_modules.**17**](vars/main.yml#L51)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.17.**name**](vars/main.yml#L51)   | str | `nfs` |    
| [cis_ubuntu_2404_kernel_modules.17.**rule**](vars/main.yml#L52)   | str | `1_1_1_10_nfs` |    
| [cis_ubuntu_2404_kernel_modules.**18**](vars/main.yml#L53)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.18.**name**](vars/main.yml#L53)   | str | `nfsd` |    
| [cis_ubuntu_2404_kernel_modules.18.**rule**](vars/main.yml#L54)   | str | `1_1_1_10_nfsd` |    
| [cis_ubuntu_2404_kernel_modules.**19**](vars/main.yml#L55)   | dict | `{}` |    
| [cis_ubuntu_2404_kernel_modules.19.**name**](vars/main.yml#L55)   | str | `smbfs_common` |    
| [cis_ubuntu_2404_kernel_modules.19.**rule**](vars/main.yml#L56)   | str | `1_1_1_10_smbfs_common` |    
| [cis_ubuntu_2404_disk_partitions](vars/main.yml#L58)   | list | `[]` |    
| [cis_ubuntu_2404_disk_partitions.**0**](vars/main.yml#L59)   | dict | `{}` |    
| [cis_ubuntu_2404_disk_partitions.0.**path**](vars/main.yml#L59)   | str | `/tmp` |    
| [cis_ubuntu_2404_disk_partitions.0.**rule**](vars/main.yml#L60)   | str | `1_1_2_1` |    
| [cis_ubuntu_2404_disk_partitions.0.**lvol**](vars/main.yml#L61)   | str | `lv_tmp` |    
| [cis_ubuntu_2404_disk_partitions.0.**size**](vars/main.yml#L62)   | str | `{{ cis_ubuntu_2404_dedicated_disk_tmp_size }}` |    
| [cis_ubuntu_2404_disk_partitions.0.**fstype**](vars/main.yml#L63)   | str | `{{ cis_ubuntu_2404_dedicated_disk_tmp_type }}` |    
| [cis_ubuntu_2404_disk_partitions.0.**sync**](vars/main.yml#L64)   | bool | `False` |    
| [cis_ubuntu_2404_disk_partitions.0.**partition**](vars/main.yml#L65)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_1_1_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.0.**nodev**](vars/main.yml#L66)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_1_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.0.**nosuid**](vars/main.yml#L67)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_1_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.0.**noexec**](vars/main.yml#L68)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_1_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.**1**](vars/main.yml#L69)   | dict | `{}` |    
| [cis_ubuntu_2404_disk_partitions.1.**path**](vars/main.yml#L69)   | str | `/home` |    
| [cis_ubuntu_2404_disk_partitions.1.**rule**](vars/main.yml#L70)   | str | `1_1_2_3` |    
| [cis_ubuntu_2404_disk_partitions.1.**lvol**](vars/main.yml#L71)   | str | `lv_home` |    
| [cis_ubuntu_2404_disk_partitions.1.**size**](vars/main.yml#L72)   | str | `{{ cis_ubuntu_2404_dedicated_disk_home_size }}` |    
| [cis_ubuntu_2404_disk_partitions.1.**fstype**](vars/main.yml#L73)   | str | `{{ cis_ubuntu_2404_dedicated_disk_home_type }}` |    
| [cis_ubuntu_2404_disk_partitions.1.**sync**](vars/main.yml#L74)   | bool | `True` |    
| [cis_ubuntu_2404_disk_partitions.1.**partition**](vars/main.yml#L75)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_3_1_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.1.**nodev**](vars/main.yml#L76)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_3_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.1.**nosuid**](vars/main.yml#L77)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_3_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.1.**noexec**](vars/main.yml#L78)   | bool | `False` |    
| [cis_ubuntu_2404_disk_partitions.**2**](vars/main.yml#L79)   | dict | `{}` |    
| [cis_ubuntu_2404_disk_partitions.2.**path**](vars/main.yml#L79)   | str | `/var` |    
| [cis_ubuntu_2404_disk_partitions.2.**rule**](vars/main.yml#L80)   | str | `1_1_2_4` |    
| [cis_ubuntu_2404_disk_partitions.2.**lvol**](vars/main.yml#L81)   | str | `lv_var` |    
| [cis_ubuntu_2404_disk_partitions.2.**size**](vars/main.yml#L82)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_size }}` |    
| [cis_ubuntu_2404_disk_partitions.2.**fstype**](vars/main.yml#L83)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_type }}` |    
| [cis_ubuntu_2404_disk_partitions.2.**sync**](vars/main.yml#L84)   | bool | `True` |    
| [cis_ubuntu_2404_disk_partitions.2.**partition**](vars/main.yml#L85)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_4_1_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.2.**nodev**](vars/main.yml#L86)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_4_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.2.**nosuid**](vars/main.yml#L87)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_4_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.2.**noexec**](vars/main.yml#L88)   | bool | `False` |    
| [cis_ubuntu_2404_disk_partitions.**3**](vars/main.yml#L89)   | dict | `{}` |    
| [cis_ubuntu_2404_disk_partitions.3.**path**](vars/main.yml#L89)   | str | `/var/tmp` |    
| [cis_ubuntu_2404_disk_partitions.3.**rule**](vars/main.yml#L90)   | str | `1_1_2_5` |    
| [cis_ubuntu_2404_disk_partitions.3.**lvol**](vars/main.yml#L91)   | str | `lv_var_tmp` |    
| [cis_ubuntu_2404_disk_partitions.3.**size**](vars/main.yml#L92)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_tmp_size }}` |    
| [cis_ubuntu_2404_disk_partitions.3.**fstype**](vars/main.yml#L93)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_tmp_type }}` |    
| [cis_ubuntu_2404_disk_partitions.3.**sync**](vars/main.yml#L94)   | bool | `True` |    
| [cis_ubuntu_2404_disk_partitions.3.**partition**](vars/main.yml#L95)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_5_1_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.3.**nodev**](vars/main.yml#L96)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_5_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.3.**nosuid**](vars/main.yml#L97)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_5_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.3.**noexec**](vars/main.yml#L98)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_5_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.**4**](vars/main.yml#L99)   | dict | `{}` |    
| [cis_ubuntu_2404_disk_partitions.4.**path**](vars/main.yml#L99)   | str | `/var/log` |    
| [cis_ubuntu_2404_disk_partitions.4.**rule**](vars/main.yml#L100)   | str | `1_1_2_6` |    
| [cis_ubuntu_2404_disk_partitions.4.**lvol**](vars/main.yml#L101)   | str | `lv_var_log` |    
| [cis_ubuntu_2404_disk_partitions.4.**size**](vars/main.yml#L102)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_log_size }}` |    
| [cis_ubuntu_2404_disk_partitions.4.**fstype**](vars/main.yml#L103)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_log_type }}` |    
| [cis_ubuntu_2404_disk_partitions.4.**sync**](vars/main.yml#L104)   | bool | `True` |    
| [cis_ubuntu_2404_disk_partitions.4.**partition**](vars/main.yml#L105)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_6_1_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.4.**nodev**](vars/main.yml#L106)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_6_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.4.**nosuid**](vars/main.yml#L107)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_6_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.4.**noexec**](vars/main.yml#L108)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_6_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.**5**](vars/main.yml#L109)   | dict | `{}` |    
| [cis_ubuntu_2404_disk_partitions.5.**path**](vars/main.yml#L109)   | str | `/var/log/audit` |    
| [cis_ubuntu_2404_disk_partitions.5.**rule**](vars/main.yml#L110)   | str | `1_1_2_7` |    
| [cis_ubuntu_2404_disk_partitions.5.**lvol**](vars/main.yml#L111)   | str | `lv_var_log_audit` |    
| [cis_ubuntu_2404_disk_partitions.5.**size**](vars/main.yml#L112)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_log_audit_size }}` |    
| [cis_ubuntu_2404_disk_partitions.5.**fstype**](vars/main.yml#L113)   | str | `{{ cis_ubuntu_2404_dedicated_disk_var_log_audit_type }}` |    
| [cis_ubuntu_2404_disk_partitions.5.**sync**](vars/main.yml#L114)   | bool | `True` |    
| [cis_ubuntu_2404_disk_partitions.5.**partition**](vars/main.yml#L115)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_7_1_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.5.**nodev**](vars/main.yml#L116)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_7_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.5.**nosuid**](vars/main.yml#L117)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_7_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_disk_partitions.5.**noexec**](vars/main.yml#L118)   | str | `{{ cis_ubuntu_2404_rule_1_1_2_7_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_required_bytes](vars/main.yml#L120)   | str | `<multiline value: folded_strip>` |    
| [cis_ubuntu_2404_packages](vars/main.yml#L127)   | list | `[]` |    
| [cis_ubuntu_2404_packages.**0**](vars/main.yml#L128)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.0.**name**](vars/main.yml#L128)   | list | `[]` |    
| [cis_ubuntu_2404_packages.0.name.**0**](vars/main.yml#L129)   | str | `apparmor` |    
| [cis_ubuntu_2404_packages.0.name.**1**](vars/main.yml#L130)   | str | `apparmor-utils` |    
| [cis_ubuntu_2404_packages.0.**state**](vars/main.yml#L131)   | str | `present` |    
| [cis_ubuntu_2404_packages.0.**rule**](vars/main.yml#L132)   | str | `1_3_1_1` |    
| [cis_ubuntu_2404_packages.**1**](vars/main.yml#L133)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.1.**name**](vars/main.yml#L133)   | str | `prelink` |    
| [cis_ubuntu_2404_packages.1.**state**](vars/main.yml#L134)   | str | `absent` |    
| [cis_ubuntu_2404_packages.1.**purge**](vars/main.yml#L135)   | bool | `True` |    
| [cis_ubuntu_2404_packages.1.**rule**](vars/main.yml#L136)   | str | `1_5_4` |    
| [cis_ubuntu_2404_packages.**2**](vars/main.yml#L137)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.2.**name**](vars/main.yml#L137)   | str | `apport` |    
| [cis_ubuntu_2404_packages.2.**state**](vars/main.yml#L138)   | str | `absent` |    
| [cis_ubuntu_2404_packages.2.**purge**](vars/main.yml#L139)   | bool | `True` |    
| [cis_ubuntu_2404_packages.2.**rule**](vars/main.yml#L140)   | str | `1_5_5` |    
| [cis_ubuntu_2404_packages.**3**](vars/main.yml#L141)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.3.**name**](vars/main.yml#L141)   | str | `gdm3` |    
| [cis_ubuntu_2404_packages.3.**state**](vars/main.yml#L142)   | str | `absent` |    
| [cis_ubuntu_2404_packages.3.**purge**](vars/main.yml#L143)   | bool | `True` |    
| [cis_ubuntu_2404_packages.3.**autoremove**](vars/main.yml#L144)   | bool | `True` |    
| [cis_ubuntu_2404_packages.3.**rule**](vars/main.yml#L145)   | str | `1_7_1` |    
| [cis_ubuntu_2404_packages.**4**](vars/main.yml#L146)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.4.**name**](vars/main.yml#L146)   | str | `xserver-common` |    
| [cis_ubuntu_2404_packages.4.**state**](vars/main.yml#L147)   | str | `absent` |    
| [cis_ubuntu_2404_packages.4.**purge**](vars/main.yml#L148)   | bool | `True` |    
| [cis_ubuntu_2404_packages.4.**autoremove**](vars/main.yml#L149)   | bool | `True` |    
| [cis_ubuntu_2404_packages.4.**rule**](vars/main.yml#L150)   | str | `2_1_20` |    
| [cis_ubuntu_2404_packages.**5**](vars/main.yml#L151)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.5.**name**](vars/main.yml#L151)   | str | `nis` |    
| [cis_ubuntu_2404_packages.5.**state**](vars/main.yml#L152)   | str | `absent` |    
| [cis_ubuntu_2404_packages.5.**purge**](vars/main.yml#L153)   | bool | `True` |    
| [cis_ubuntu_2404_packages.5.**autoremove**](vars/main.yml#L154)   | bool | `True` |    
| [cis_ubuntu_2404_packages.5.**rule**](vars/main.yml#L155)   | str | `2_2_1` |    
| [cis_ubuntu_2404_packages.**6**](vars/main.yml#L156)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.6.**name**](vars/main.yml#L156)   | str | `rsh-client` |    
| [cis_ubuntu_2404_packages.6.**state**](vars/main.yml#L157)   | str | `absent` |    
| [cis_ubuntu_2404_packages.6.**purge**](vars/main.yml#L158)   | bool | `True` |    
| [cis_ubuntu_2404_packages.6.**autoremove**](vars/main.yml#L159)   | bool | `True` |    
| [cis_ubuntu_2404_packages.6.**rule**](vars/main.yml#L160)   | str | `2_2_2` |    
| [cis_ubuntu_2404_packages.**7**](vars/main.yml#L161)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.7.**name**](vars/main.yml#L161)   | str | `rsh-client` |    
| [cis_ubuntu_2404_packages.7.**state**](vars/main.yml#L162)   | str | `absent` |    
| [cis_ubuntu_2404_packages.7.**purge**](vars/main.yml#L163)   | bool | `True` |    
| [cis_ubuntu_2404_packages.7.**autoremove**](vars/main.yml#L164)   | bool | `True` |    
| [cis_ubuntu_2404_packages.7.**rule**](vars/main.yml#L165)   | str | `2_2_3` |    
| [cis_ubuntu_2404_packages.**8**](vars/main.yml#L166)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.8.**name**](vars/main.yml#L166)   | list | `[]` |    
| [cis_ubuntu_2404_packages.8.name.**0**](vars/main.yml#L167)   | str | `inetutils-telnet` |    
| [cis_ubuntu_2404_packages.8.name.**1**](vars/main.yml#L167)   | str | `telnet` |    
| [cis_ubuntu_2404_packages.8.**state**](vars/main.yml#L169)   | str | `absent` |    
| [cis_ubuntu_2404_packages.8.**purge**](vars/main.yml#L170)   | bool | `True` |    
| [cis_ubuntu_2404_packages.8.**autoremove**](vars/main.yml#L171)   | bool | `True` |    
| [cis_ubuntu_2404_packages.8.**rule**](vars/main.yml#L172)   | str | `2_2_4` |    
| [cis_ubuntu_2404_packages.**9**](vars/main.yml#L173)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.9.**name**](vars/main.yml#L173)   | str | `ldap-utils` |    
| [cis_ubuntu_2404_packages.9.**state**](vars/main.yml#L174)   | str | `absent` |    
| [cis_ubuntu_2404_packages.9.**purge**](vars/main.yml#L175)   | bool | `True` |    
| [cis_ubuntu_2404_packages.9.**autoremove**](vars/main.yml#L176)   | bool | `True` |    
| [cis_ubuntu_2404_packages.9.**rule**](vars/main.yml#L177)   | str | `2_2_5` |    
| [cis_ubuntu_2404_packages.**10**](vars/main.yml#L178)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.10.**name**](vars/main.yml#L178)   | list | `[]` |    
| [cis_ubuntu_2404_packages.10.name.**0**](vars/main.yml#L179)   | str | `ftp` |    
| [cis_ubuntu_2404_packages.10.name.**1**](vars/main.yml#L180)   | str | `tnftp` |    
| [cis_ubuntu_2404_packages.10.**state**](vars/main.yml#L181)   | str | `absent` |    
| [cis_ubuntu_2404_packages.10.**purge**](vars/main.yml#L182)   | bool | `True` |    
| [cis_ubuntu_2404_packages.10.**autoremove**](vars/main.yml#L183)   | bool | `True` |    
| [cis_ubuntu_2404_packages.10.**rule**](vars/main.yml#L184)   | str | `2_2_6` |    
| [cis_ubuntu_2404_packages.**11**](vars/main.yml#L185)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.11.**name**](vars/main.yml#L185)   | str | `chrony` |    
| [cis_ubuntu_2404_packages.11.**state**](vars/main.yml#L186)   | str | `{{ 'present' if cis_ubuntu_2404_ntp_daemon == 'chrony' else 'absent' }}` |    
| [cis_ubuntu_2404_packages.11.**purge**](vars/main.yml#L187)   | str | `{{ false if cis_ubuntu_2404_ntp_daemon == 'chrony' else true }}` |    
| [cis_ubuntu_2404_packages.11.**autoremove**](vars/main.yml#L188)   | str | `{{ false if cis_ubuntu_2404_ntp_daemon == 'chrony' else true }}` |    
| [cis_ubuntu_2404_packages.11.**rule**](vars/main.yml#L189)   | str | `2_3_1_1` |    
| [cis_ubuntu_2404_packages.**12**](vars/main.yml#L190)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.12.**name**](vars/main.yml#L190)   | str | `systemd-timesyncd` |    
| [cis_ubuntu_2404_packages.12.**state**](vars/main.yml#L191)   | str | `{{ 'present' if cis_ubuntu_2404_ntp_daemon == 'systemd-timesyncd' else 'absent' }}` |    
| [cis_ubuntu_2404_packages.12.**purge**](vars/main.yml#L192)   | str | `{{ false if cis_ubuntu_2404_ntp_daemon == 'systemd-timesyncd' else true }}` |    
| [cis_ubuntu_2404_packages.12.**autoremove**](vars/main.yml#L193)   | str | `{{ false if cis_ubuntu_2404_ntp_daemon == 'systemd-timesyncd' else true }}` |    
| [cis_ubuntu_2404_packages.12.**rule**](vars/main.yml#L194)   | str | `2_3_1_1` |    
| [cis_ubuntu_2404_packages.**13**](vars/main.yml#L195)   | dict | `{}` |    
| [cis_ubuntu_2404_packages.13.**name**](vars/main.yml#L195)   | str | `ntp` |    
| [cis_ubuntu_2404_packages.13.**state**](vars/main.yml#L196)   | str | `absent` |    
| [cis_ubuntu_2404_packages.13.**purge**](vars/main.yml#L197)   | bool | `True` |    
| [cis_ubuntu_2404_packages.13.**autoremove**](vars/main.yml#L198)   | bool | `True` |    
| [cis_ubuntu_2404_packages.13.**rule**](vars/main.yml#L199)   | str | `2_3_1_1` |    
| [cis_ubuntu_2404_package_diverts](vars/main.yml#L201)   | list | `[]` |    
| [cis_ubuntu_2404_package_diverts.**0**](vars/main.yml#L202)   | dict | `{}` |    
| [cis_ubuntu_2404_package_diverts.0.**path**](vars/main.yml#L202)   | str | `/etc/issue` |    
| [cis_ubuntu_2404_package_diverts.0.**rule**](vars/main.yml#L203)   | str | `1_6_2` |    
| [cis_ubuntu_2404_package_diverts.**1**](vars/main.yml#L204)   | dict | `{}` |    
| [cis_ubuntu_2404_package_diverts.1.**path**](vars/main.yml#L204)   | str | `/etc/issue.net` |    
| [cis_ubuntu_2404_package_diverts.1.**rule**](vars/main.yml#L205)   | str | `1_6_3` |    
| [cis_ubuntu_2404_sysctl](vars/main.yml#L207)   | list | `[]` |    
| [cis_ubuntu_2404_sysctl.**0**](vars/main.yml#L208)   | dict | `{}` |    
| [cis_ubuntu_2404_sysctl.0.**name**](vars/main.yml#L208)   | str | `kernel.randomize_va_space` |    
| [cis_ubuntu_2404_sysctl.0.**value**](vars/main.yml#L209)   | str | `2` |    
| [cis_ubuntu_2404_sysctl.0.**state**](vars/main.yml#L210)   | str | `present` |    
| [cis_ubuntu_2404_sysctl.0.**rule**](vars/main.yml#L211)   | str | `1_5_1` |    
| [cis_ubuntu_2404_sysctl.**1**](vars/main.yml#L212)   | dict | `{}` |    
| [cis_ubuntu_2404_sysctl.1.**name**](vars/main.yml#L212)   | str | `kernel.yama.ptrace_scope` |    
| [cis_ubuntu_2404_sysctl.1.**value**](vars/main.yml#L213)   | str | `{{ cis_ubuntu_2404_rule_1_5_2_scope }}` |    
| [cis_ubuntu_2404_sysctl.1.**state**](vars/main.yml#L214)   | str | `present` |    
| [cis_ubuntu_2404_sysctl.1.**rule**](vars/main.yml#L215)   | str | `1_5_2` |    
| [cis_ubuntu_2404_sysctl.**2**](vars/main.yml#L216)   | dict | `{}` |    
| [cis_ubuntu_2404_sysctl.2.**name**](vars/main.yml#L216)   | str | `fs.suid_dumpable` |    
| [cis_ubuntu_2404_sysctl.2.**value**](vars/main.yml#L217)   | str | `0` |    
| [cis_ubuntu_2404_sysctl.2.**state**](vars/main.yml#L218)   | str | `present` |    
| [cis_ubuntu_2404_sysctl.2.**rule**](vars/main.yml#L219)   | str | `1_5_3` |    
| [cis_ubuntu_2404_banners](vars/main.yml#L221)   | list | `[]` |    
| [cis_ubuntu_2404_banners.**0**](vars/main.yml#L222)   | dict | `{}` |    
| [cis_ubuntu_2404_banners.0.**file**](vars/main.yml#L222)   | str | `motd` |    
| [cis_ubuntu_2404_banners.0.**update_contents**](vars/main.yml#L223)   | str | `{{ cis_ubuntu_2404_rule_1_6_1_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_banners.0.**contents_rule**](vars/main.yml#L224)   | str | `1.6.1` |    
| [cis_ubuntu_2404_banners.0.**update_access**](vars/main.yml#L225)   | str | `{{ cis_ubuntu_2404_rule_1_6_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_banners.0.**update_rule**](vars/main.yml#L226)   | str | `1.6.4` |    
| [cis_ubuntu_2404_banners.**1**](vars/main.yml#L227)   | dict | `{}` |    
| [cis_ubuntu_2404_banners.1.**file**](vars/main.yml#L227)   | str | `issue` |    
| [cis_ubuntu_2404_banners.1.**update_contents**](vars/main.yml#L228)   | str | `{{ cis_ubuntu_2404_rule_1_6_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_banners.1.**contents_rule**](vars/main.yml#L229)   | str | `1.6.2` |    
| [cis_ubuntu_2404_banners.1.**update_access**](vars/main.yml#L230)   | str | `{{ cis_ubuntu_2404_rule_1_6_5_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_banners.1.**update_rule**](vars/main.yml#L231)   | str | `1.6.5` |    
| [cis_ubuntu_2404_banners.**2**](vars/main.yml#L232)   | dict | `{}` |    
| [cis_ubuntu_2404_banners.2.**file**](vars/main.yml#L232)   | str | `issue.net` |    
| [cis_ubuntu_2404_banners.2.**update_contents**](vars/main.yml#L233)   | str | `{{ cis_ubuntu_2404_rule_1_6_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_banners.2.**contents_rule**](vars/main.yml#L234)   | str | `1.6.3` |    
| [cis_ubuntu_2404_banners.2.**update_access**](vars/main.yml#L235)   | str | `{{ cis_ubuntu_2404_rule_1_6_6_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_banners.2.**update_rule**](vars/main.yml#L236)   | str | `1.6.6` |    
| [cis_ubuntu_2404_gdm_lines](vars/main.yml#L238)   | list | `[]` |    
| [cis_ubuntu_2404_gdm_lines.**0**](vars/main.yml#L239)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.0.**path**](vars/main.yml#L239)   | str | `/etc/dconf/db/gdm.d/01-banner-message` |    
| [cis_ubuntu_2404_gdm_lines.0.**regexp**](vars/main.yml#L240)   | str | `^\[org\/gnome\/login-screen\]` |    
| [cis_ubuntu_2404_gdm_lines.0.**line**](vars/main.yml#L241)   | str | `[org/gnome/login-screen]` |    
| [cis_ubuntu_2404_gdm_lines.0.**insertafter**](vars/main.yml#L242)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.0.**rules**](vars/main.yml#L243)   | str | `1.7.2` |    
| [cis_ubuntu_2404_gdm_lines.0.**enabled**](vars/main.yml#L244)   | str | `{{ cis_ubuntu_2404_rule_1_7_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**1**](vars/main.yml#L245)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.1.**path**](vars/main.yml#L245)   | str | `/etc/dconf/db/gdm.d/01-banner-message` |    
| [cis_ubuntu_2404_gdm_lines.1.**regexp**](vars/main.yml#L246)   | str | `^banner-message-enable` |    
| [cis_ubuntu_2404_gdm_lines.1.**line**](vars/main.yml#L247)   | str | `banner-message-enable=true` |    
| [cis_ubuntu_2404_gdm_lines.1.**insertafter**](vars/main.yml#L248)   | str | `\[org\/gnome\/login-screen\]` |    
| [cis_ubuntu_2404_gdm_lines.1.**rules**](vars/main.yml#L249)   | str | `1.7.2` |    
| [cis_ubuntu_2404_gdm_lines.1.**enabled**](vars/main.yml#L250)   | str | `{{ cis_ubuntu_2404_rule_1_7_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**2**](vars/main.yml#L251)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.2.**path**](vars/main.yml#L251)   | str | `/etc/dconf/db/gdm.d/01-banner-message` |    
| [cis_ubuntu_2404_gdm_lines.2.**regexp**](vars/main.yml#L252)   | str | `^banner-message-text` |    
| [cis_ubuntu_2404_gdm_lines.2.**line**](vars/main.yml#L253)   | str | `banner-message-text={{ cis_ubuntu_2404_gui_banner_text ¦ to_json }}` |    
| [cis_ubuntu_2404_gdm_lines.2.**insertafter**](vars/main.yml#L254)   | str | `banner-message-enable=true` |    
| [cis_ubuntu_2404_gdm_lines.2.**rules**](vars/main.yml#L255)   | str | `1.7.2` |    
| [cis_ubuntu_2404_gdm_lines.2.**enabled**](vars/main.yml#L256)   | str | `{{ cis_ubuntu_2404_rule_1_7_2_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**3**](vars/main.yml#L258)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.3.**path**](vars/main.yml#L258)   | str | `/etc/dconf/profile/gdm` |    
| [cis_ubuntu_2404_gdm_lines.3.**regexp**](vars/main.yml#L259)   | str | `^user-db:user` |    
| [cis_ubuntu_2404_gdm_lines.3.**line**](vars/main.yml#L260)   | str | `user-db:user` |    
| [cis_ubuntu_2404_gdm_lines.3.**insertafter**](vars/main.yml#L261)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.3.**rules**](vars/main.yml#L262)   | list | `[]` |    
| [cis_ubuntu_2404_gdm_lines.3.rules.**0**](vars/main.yml#L262)   | str | `1.7.2` |    
| [cis_ubuntu_2404_gdm_lines.3.rules.**1**](vars/main.yml#L262)   | str | `1.7.3` |    
| [cis_ubuntu_2404_gdm_lines.3.**enabled**](vars/main.yml#L263)   | str | `{{ cis_ubuntu_2404_rule_1_7_2_enabled ¦ bool or cis_ubuntu_2404_rule_1_7_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**4**](vars/main.yml#L264)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.4.**path**](vars/main.yml#L264)   | str | `/etc/dconf/profile/gdm` |    
| [cis_ubuntu_2404_gdm_lines.4.**regexp**](vars/main.yml#L265)   | str | `^system-db:gdm` |    
| [cis_ubuntu_2404_gdm_lines.4.**line**](vars/main.yml#L266)   | str | `system-db:gdm` |    
| [cis_ubuntu_2404_gdm_lines.4.**insertafter**](vars/main.yml#L267)   | str | `user-db:user` |    
| [cis_ubuntu_2404_gdm_lines.4.**rules**](vars/main.yml#L268)   | list | `[]` |    
| [cis_ubuntu_2404_gdm_lines.4.rules.**0**](vars/main.yml#L268)   | str | `1.7.2` |    
| [cis_ubuntu_2404_gdm_lines.4.rules.**1**](vars/main.yml#L268)   | str | `1.7.3` |    
| [cis_ubuntu_2404_gdm_lines.4.**enabled**](vars/main.yml#L269)   | str | `{{ cis_ubuntu_2404_rule_1_7_2_enabled ¦ bool or cis_ubuntu_2404_rule_1_7_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**5**](vars/main.yml#L270)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.5.**path**](vars/main.yml#L270)   | str | `/etc/dconf/profile/gdm` |    
| [cis_ubuntu_2404_gdm_lines.5.**regexp**](vars/main.yml#L271)   | str | `^file-db:/usr/share/gdm/greeter-dconf-defaults` |    
| [cis_ubuntu_2404_gdm_lines.5.**line**](vars/main.yml#L272)   | str | `file-db:/usr/share/gdm/greeter-dconf-defaults` |    
| [cis_ubuntu_2404_gdm_lines.5.**insertafter**](vars/main.yml#L273)   | str | `system-db:gdm` |    
| [cis_ubuntu_2404_gdm_lines.5.**rules**](vars/main.yml#L274)   | list | `[]` |    
| [cis_ubuntu_2404_gdm_lines.5.rules.**0**](vars/main.yml#L274)   | str | `1.7.2` |    
| [cis_ubuntu_2404_gdm_lines.5.rules.**1**](vars/main.yml#L274)   | str | `1.7.3` |    
| [cis_ubuntu_2404_gdm_lines.5.**enabled**](vars/main.yml#L275)   | str | `{{ cis_ubuntu_2404_rule_1_7_2_enabled ¦ bool or cis_ubuntu_2404_rule_1_7_3_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**6**](vars/main.yml#L277)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.6.**path**](vars/main.yml#L277)   | str | `/etc/dconf/profile/local` |    
| [cis_ubuntu_2404_gdm_lines.6.**regexp**](vars/main.yml#L278)   | str | `^user-db:user` |    
| [cis_ubuntu_2404_gdm_lines.6.**line**](vars/main.yml#L279)   | str | `user-db:user` |    
| [cis_ubuntu_2404_gdm_lines.6.**insertafter**](vars/main.yml#L280)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.6.**rules**](vars/main.yml#L281)   | str | `1.7.4` |    
| [cis_ubuntu_2404_gdm_lines.6.**enabled**](vars/main.yml#L282)   | str | `{{ cis_ubuntu_2404_rule_1_7_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**7**](vars/main.yml#L283)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.7.**path**](vars/main.yml#L283)   | str | `/etc/dconf/profile/local` |    
| [cis_ubuntu_2404_gdm_lines.7.**regexp**](vars/main.yml#L284)   | str | `^system-db:local` |    
| [cis_ubuntu_2404_gdm_lines.7.**line**](vars/main.yml#L285)   | str | `system-db:local` |    
| [cis_ubuntu_2404_gdm_lines.7.**insertafter**](vars/main.yml#L286)   | str | `user-db:user` |    
| [cis_ubuntu_2404_gdm_lines.7.**rules**](vars/main.yml#L287)   | str | `1.7.4` |    
| [cis_ubuntu_2404_gdm_lines.7.**enabled**](vars/main.yml#L288)   | str | `{{ cis_ubuntu_2404_rule_1_7_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**8**](vars/main.yml#L289)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.8.**path**](vars/main.yml#L289)   | str | `/etc/dconf/db/local.d/00-screensaver` |    
| [cis_ubuntu_2404_gdm_lines.8.**regexp**](vars/main.yml#L290)   | str | `^\[org\/gnome\/desktop\/session\]` |    
| [cis_ubuntu_2404_gdm_lines.8.**line**](vars/main.yml#L291)   | str | `[org/gnome/desktop/session]` |    
| [cis_ubuntu_2404_gdm_lines.8.**insertafter**](vars/main.yml#L292)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.8.**rules**](vars/main.yml#L293)   | str | `1.7.4` |    
| [cis_ubuntu_2404_gdm_lines.8.**enabled**](vars/main.yml#L294)   | str | `{{ cis_ubuntu_2404_rule_1_7_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**9**](vars/main.yml#L295)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.9.**path**](vars/main.yml#L295)   | str | `/etc/dconf/db/local.d/00-screensaver` |    
| [cis_ubuntu_2404_gdm_lines.9.**regexp**](vars/main.yml#L296)   | str | `^idle-delay=` |    
| [cis_ubuntu_2404_gdm_lines.9.**line**](vars/main.yml#L297)   | str | `idle-delay=uint32 180` |    
| [cis_ubuntu_2404_gdm_lines.9.**insertafter**](vars/main.yml#L298)   | str | `\[org\/gnome\/desktop\/session]` |    
| [cis_ubuntu_2404_gdm_lines.9.**rules**](vars/main.yml#L299)   | str | `1.7.4` |    
| [cis_ubuntu_2404_gdm_lines.9.**enabled**](vars/main.yml#L300)   | str | `{{ cis_ubuntu_2404_rule_1_7_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**10**](vars/main.yml#L301)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.10.**path**](vars/main.yml#L301)   | str | `/etc/dconf/db/local.d/00-screensaver` |    
| [cis_ubuntu_2404_gdm_lines.10.**regexp**](vars/main.yml#L302)   | str | `^\[org\/gnome\/desktop\/screensaver]` |    
| [cis_ubuntu_2404_gdm_lines.10.**line**](vars/main.yml#L303)   | str | `[org/gnome/desktop/screensaver]` |    
| [cis_ubuntu_2404_gdm_lines.10.**insertafter**](vars/main.yml#L304)   | str | `idle-delay=uint32 180` |    
| [cis_ubuntu_2404_gdm_lines.10.**rules**](vars/main.yml#L305)   | str | `1.7.4` |    
| [cis_ubuntu_2404_gdm_lines.10.**enabled**](vars/main.yml#L306)   | str | `{{ cis_ubuntu_2404_rule_1_7_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**11**](vars/main.yml#L307)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.11.**path**](vars/main.yml#L307)   | str | `/etc/dconf/db/local.d/00-screensaver` |    
| [cis_ubuntu_2404_gdm_lines.11.**regexp**](vars/main.yml#L308)   | str | `^lock-delay=` |    
| [cis_ubuntu_2404_gdm_lines.11.**line**](vars/main.yml#L309)   | str | `lock-delay=uint32 0` |    
| [cis_ubuntu_2404_gdm_lines.11.**insertafter**](vars/main.yml#L310)   | str | `\[org\/gnome\/desktop\/screensaver]` |    
| [cis_ubuntu_2404_gdm_lines.11.**rules**](vars/main.yml#L311)   | str | `1.7.4` |    
| [cis_ubuntu_2404_gdm_lines.11.**enabled**](vars/main.yml#L312)   | str | `{{ cis_ubuntu_2404_rule_1_7_4_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**12**](vars/main.yml#L314)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.12.**path**](vars/main.yml#L314)   | str | `/etc/dconf/db/local.d/locks/00-screensaver` |    
| [cis_ubuntu_2404_gdm_lines.12.**regexp**](vars/main.yml#L315)   | str | `^/org/gnome/desktop/session/idle-delay` |    
| [cis_ubuntu_2404_gdm_lines.12.**line**](vars/main.yml#L316)   | str | `/org/gnome/desktop/session/idle-delay` |    
| [cis_ubuntu_2404_gdm_lines.12.**insertafter**](vars/main.yml#L317)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.12.**rules**](vars/main.yml#L318)   | str | `1.7.5` |    
| [cis_ubuntu_2404_gdm_lines.12.**enabled**](vars/main.yml#L319)   | str | `{{ cis_ubuntu_2404_rule_1_7_5_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**13**](vars/main.yml#L320)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.13.**path**](vars/main.yml#L320)   | str | `/etc/dconf/db/local.d/locks/00-screensaver` |    
| [cis_ubuntu_2404_gdm_lines.13.**regexp**](vars/main.yml#L321)   | str | `^/org/gnome/desktop/screensaver/lock-delay` |    
| [cis_ubuntu_2404_gdm_lines.13.**line**](vars/main.yml#L322)   | str | `/org/gnome/desktop/screensaver/lock-delay` |    
| [cis_ubuntu_2404_gdm_lines.13.**insertafter**](vars/main.yml#L323)   | str | `/org/gnome/desktop/session/idle-delay` |    
| [cis_ubuntu_2404_gdm_lines.13.**rules**](vars/main.yml#L324)   | str | `1.7.5` |    
| [cis_ubuntu_2404_gdm_lines.13.**enabled**](vars/main.yml#L325)   | str | `{{ cis_ubuntu_2404_rule_1_7_5_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**14**](vars/main.yml#L327)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.14.**path**](vars/main.yml#L327)   | str | `/etc/dconf/db/local.d/00-media-automount` |    
| [cis_ubuntu_2404_gdm_lines.14.**regexp**](vars/main.yml#L328)   | str | `^\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.14.**line**](vars/main.yml#L329)   | str | `[org/gnome/desktop/media-handling]` |    
| [cis_ubuntu_2404_gdm_lines.14.**insertafter**](vars/main.yml#L330)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.14.**rules**](vars/main.yml#L331)   | str | `1.7.6` |    
| [cis_ubuntu_2404_gdm_lines.14.**enabled**](vars/main.yml#L332)   | str | `{{ cis_ubuntu_2404_rule_1_7_6_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**15**](vars/main.yml#L333)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.15.**path**](vars/main.yml#L333)   | str | `/etc/dconf/db/local.d/00-media-automount` |    
| [cis_ubuntu_2404_gdm_lines.15.**regexp**](vars/main.yml#L334)   | str | `^automount=` |    
| [cis_ubuntu_2404_gdm_lines.15.**line**](vars/main.yml#L335)   | str | `automount=false` |    
| [cis_ubuntu_2404_gdm_lines.15.**insertafter**](vars/main.yml#L336)   | str | `\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.15.**rules**](vars/main.yml#L337)   | str | `1.7.6` |    
| [cis_ubuntu_2404_gdm_lines.15.**enabled**](vars/main.yml#L338)   | str | `{{ cis_ubuntu_2404_rule_1_7_6_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**16**](vars/main.yml#L339)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.16.**path**](vars/main.yml#L339)   | str | `/etc/dconf/db/local.d/00-media-automount` |    
| [cis_ubuntu_2404_gdm_lines.16.**regexp**](vars/main.yml#L340)   | str | `^automount-open=` |    
| [cis_ubuntu_2404_gdm_lines.16.**line**](vars/main.yml#L341)   | str | `automount-open=false` |    
| [cis_ubuntu_2404_gdm_lines.16.**insertafter**](vars/main.yml#L342)   | str | `automount=false` |    
| [cis_ubuntu_2404_gdm_lines.16.**rules**](vars/main.yml#L343)   | str | `1.7.6` |    
| [cis_ubuntu_2404_gdm_lines.16.**enabled**](vars/main.yml#L344)   | str | `{{ cis_ubuntu_2404_rule_1_7_6_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**17**](vars/main.yml#L346)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.17.**path**](vars/main.yml#L346)   | str | `/etc/dconf/db/local.d/locks/00-media-automount` |    
| [cis_ubuntu_2404_gdm_lines.17.**regexp**](vars/main.yml#L347)   | str | `^\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.17.**line**](vars/main.yml#L348)   | str | `[org/gnome/desktop/media-handling]` |    
| [cis_ubuntu_2404_gdm_lines.17.**insertafter**](vars/main.yml#L349)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.17.**rules**](vars/main.yml#L350)   | str | `1.7.7` |    
| [cis_ubuntu_2404_gdm_lines.17.**enabled**](vars/main.yml#L351)   | str | `{{ cis_ubuntu_2404_rule_1_7_7_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**18**](vars/main.yml#L352)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.18.**path**](vars/main.yml#L352)   | str | `/etc/dconf/db/local.d/locks/00-media-automount` |    
| [cis_ubuntu_2404_gdm_lines.18.**regexp**](vars/main.yml#L353)   | str | `^automount=` |    
| [cis_ubuntu_2404_gdm_lines.18.**line**](vars/main.yml#L354)   | str | `automount=false` |    
| [cis_ubuntu_2404_gdm_lines.18.**insertafter**](vars/main.yml#L355)   | str | `\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.18.**rules**](vars/main.yml#L356)   | str | `1.7.7` |    
| [cis_ubuntu_2404_gdm_lines.18.**enabled**](vars/main.yml#L357)   | str | `{{ cis_ubuntu_2404_rule_1_7_7_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**19**](vars/main.yml#L358)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.19.**path**](vars/main.yml#L358)   | str | `/etc/dconf/db/local.d/locks/00-media-automount` |    
| [cis_ubuntu_2404_gdm_lines.19.**regexp**](vars/main.yml#L359)   | str | `^automount-open=` |    
| [cis_ubuntu_2404_gdm_lines.19.**line**](vars/main.yml#L360)   | str | `automount-open=false` |    
| [cis_ubuntu_2404_gdm_lines.19.**insertafter**](vars/main.yml#L361)   | str | `automount=false` |    
| [cis_ubuntu_2404_gdm_lines.19.**rules**](vars/main.yml#L362)   | str | `1.7.7` |    
| [cis_ubuntu_2404_gdm_lines.19.**enabled**](vars/main.yml#L363)   | str | `{{ cis_ubuntu_2404_rule_1_7_7_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**20**](vars/main.yml#L365)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.20.**path**](vars/main.yml#L365)   | str | `/etc/dconf/db/local.d/00-media-autorun` |    
| [cis_ubuntu_2404_gdm_lines.20.**regexp**](vars/main.yml#L366)   | str | `^\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.20.**line**](vars/main.yml#L367)   | str | `[org/gnome/desktop/media-handling]` |    
| [cis_ubuntu_2404_gdm_lines.20.**insertafter**](vars/main.yml#L368)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.20.**rules**](vars/main.yml#L369)   | str | `1.7.8` |    
| [cis_ubuntu_2404_gdm_lines.20.**enabled**](vars/main.yml#L370)   | str | `{{ cis_ubuntu_2404_rule_1_7_8_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**21**](vars/main.yml#L371)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.21.**path**](vars/main.yml#L371)   | str | `/etc/dconf/db/local.d/00-media-autorun` |    
| [cis_ubuntu_2404_gdm_lines.21.**regexp**](vars/main.yml#L372)   | str | `^autorun-never=` |    
| [cis_ubuntu_2404_gdm_lines.21.**line**](vars/main.yml#L373)   | str | `autorun-never=true` |    
| [cis_ubuntu_2404_gdm_lines.21.**insertafter**](vars/main.yml#L374)   | str | `\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.21.**rules**](vars/main.yml#L375)   | str | `1.7.8` |    
| [cis_ubuntu_2404_gdm_lines.21.**enabled**](vars/main.yml#L376)   | str | `{{ cis_ubuntu_2404_rule_1_7_8_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**22**](vars/main.yml#L378)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.22.**path**](vars/main.yml#L378)   | str | `/etc/dconf/db/local.d/locks/00-media-autorun` |    
| [cis_ubuntu_2404_gdm_lines.22.**regexp**](vars/main.yml#L379)   | str | `^\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.22.**line**](vars/main.yml#L380)   | str | `[org/gnome/desktop/media-handling]` |    
| [cis_ubuntu_2404_gdm_lines.22.**insertafter**](vars/main.yml#L381)   | str | `EOF` |    
| [cis_ubuntu_2404_gdm_lines.22.**rules**](vars/main.yml#L382)   | str | `1.7.9` |    
| [cis_ubuntu_2404_gdm_lines.22.**enabled**](vars/main.yml#L383)   | str | `{{ cis_ubuntu_2404_rule_1_7_9_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_gdm_lines.**23**](vars/main.yml#L384)   | dict | `{}` |    
| [cis_ubuntu_2404_gdm_lines.23.**path**](vars/main.yml#L384)   | str | `/etc/dconf/db/local.d/locks/00-media-autorun` |    
| [cis_ubuntu_2404_gdm_lines.23.**regexp**](vars/main.yml#L385)   | str | `^autorun-never=` |    
| [cis_ubuntu_2404_gdm_lines.23.**line**](vars/main.yml#L386)   | str | `autorun-never=true` |    
| [cis_ubuntu_2404_gdm_lines.23.**insertafter**](vars/main.yml#L387)   | str | `\[org\/gnome\/desktop\/media-handling\]` |    
| [cis_ubuntu_2404_gdm_lines.23.**rules**](vars/main.yml#L388)   | str | `1.7.9` |    
| [cis_ubuntu_2404_gdm_lines.23.**enabled**](vars/main.yml#L389)   | str | `{{ cis_ubuntu_2404_rule_1_7_9_enabled ¦ bool }}` |    
| [cis_ubuntu_2404_services](vars/main.yml#L391)   | list | `[]` |    
| [cis_ubuntu_2404_services.**0**](vars/main.yml#L392)   | dict | `{}` |    
| [cis_ubuntu_2404_services.0.**name**](vars/main.yml#L392)   | list | `[]` |    
| [cis_ubuntu_2404_services.0.name.**0**](vars/main.yml#L392)   | str | `autofs` |    
| [cis_ubuntu_2404_services.0.**state**](vars/main.yml#L393)   | str | `stopped` |    
| [cis_ubuntu_2404_services.0.**enabled**](vars/main.yml#L394)   | bool | `False` |    
| [cis_ubuntu_2404_services.0.**masked**](vars/main.yml#L395)   | bool | `True` |    
| [cis_ubuntu_2404_services.0.**rule**](vars/main.yml#L396)   | str | `2_1_1` |    
| [cis_ubuntu_2404_services.**1**](vars/main.yml#L397)   | dict | `{}` |    
| [cis_ubuntu_2404_services.1.**name**](vars/main.yml#L397)   | list | `[]` |    
| [cis_ubuntu_2404_services.1.name.**0**](vars/main.yml#L397)   | str | `avahi-daemon.service` |    
| [cis_ubuntu_2404_services.1.name.**1**](vars/main.yml#L397)   | str | `avahi-daemon.socket` |    
| [cis_ubuntu_2404_services.1.**state**](vars/main.yml#L398)   | str | `stopped` |    
| [cis_ubuntu_2404_services.1.**enabled**](vars/main.yml#L399)   | bool | `False` |    
| [cis_ubuntu_2404_services.1.**masked**](vars/main.yml#L400)   | bool | `True` |    
| [cis_ubuntu_2404_services.1.**rule**](vars/main.yml#L401)   | str | `2_1_2` |    
| [cis_ubuntu_2404_services.**2**](vars/main.yml#L402)   | dict | `{}` |    
| [cis_ubuntu_2404_services.2.**name**](vars/main.yml#L402)   | list | `[]` |    
| [cis_ubuntu_2404_services.2.name.**0**](vars/main.yml#L402)   | str | `isc-dhcp-server` |    
| [cis_ubuntu_2404_services.2.name.**1**](vars/main.yml#L402)   | str | `isc-dhcp-server6` |    
| [cis_ubuntu_2404_services.2.**state**](vars/main.yml#L403)   | str | `stopped` |    
| [cis_ubuntu_2404_services.2.**enabled**](vars/main.yml#L404)   | bool | `False` |    
| [cis_ubuntu_2404_services.2.**masked**](vars/main.yml#L405)   | bool | `True` |    
| [cis_ubuntu_2404_services.2.**rule**](vars/main.yml#L406)   | str | `2_1_3` |    
| [cis_ubuntu_2404_services.**3**](vars/main.yml#L407)   | dict | `{}` |    
| [cis_ubuntu_2404_services.3.**name**](vars/main.yml#L407)   | list | `[]` |    
| [cis_ubuntu_2404_services.3.name.**0**](vars/main.yml#L407)   | str | `named` |    
| [cis_ubuntu_2404_services.3.**state**](vars/main.yml#L408)   | str | `stopped` |    
| [cis_ubuntu_2404_services.3.**enabled**](vars/main.yml#L409)   | bool | `False` |    
| [cis_ubuntu_2404_services.3.**masked**](vars/main.yml#L410)   | bool | `True` |    
| [cis_ubuntu_2404_services.3.**rule**](vars/main.yml#L411)   | str | `2_1_4` |    
| [cis_ubuntu_2404_services.**4**](vars/main.yml#L412)   | dict | `{}` |    
| [cis_ubuntu_2404_services.4.**name**](vars/main.yml#L412)   | list | `[]` |    
| [cis_ubuntu_2404_services.4.name.**0**](vars/main.yml#L412)   | str | `dnsmasq` |    
| [cis_ubuntu_2404_services.4.**state**](vars/main.yml#L413)   | str | `stopped` |    
| [cis_ubuntu_2404_services.4.**enabled**](vars/main.yml#L414)   | bool | `False` |    
| [cis_ubuntu_2404_services.4.**masked**](vars/main.yml#L415)   | bool | `True` |    
| [cis_ubuntu_2404_services.4.**rule**](vars/main.yml#L416)   | str | `2_1_5` |    
| [cis_ubuntu_2404_services.**5**](vars/main.yml#L417)   | dict | `{}` |    
| [cis_ubuntu_2404_services.5.**name**](vars/main.yml#L417)   | list | `[]` |    
| [cis_ubuntu_2404_services.5.name.**0**](vars/main.yml#L417)   | str | `vsftpd` |    
| [cis_ubuntu_2404_services.5.**state**](vars/main.yml#L418)   | str | `stopped` |    
| [cis_ubuntu_2404_services.5.**enabled**](vars/main.yml#L419)   | bool | `False` |    
| [cis_ubuntu_2404_services.5.**masked**](vars/main.yml#L420)   | bool | `True` |    
| [cis_ubuntu_2404_services.5.**rule**](vars/main.yml#L421)   | str | `2_1_6` |    
| [cis_ubuntu_2404_services.**6**](vars/main.yml#L422)   | dict | `{}` |    
| [cis_ubuntu_2404_services.6.**name**](vars/main.yml#L422)   | list | `[]` |    
| [cis_ubuntu_2404_services.6.name.**0**](vars/main.yml#L422)   | str | `slapd` |    
| [cis_ubuntu_2404_services.6.**state**](vars/main.yml#L423)   | str | `stopped` |    
| [cis_ubuntu_2404_services.6.**enabled**](vars/main.yml#L424)   | bool | `False` |    
| [cis_ubuntu_2404_services.6.**masked**](vars/main.yml#L425)   | bool | `True` |    
| [cis_ubuntu_2404_services.6.**rule**](vars/main.yml#L426)   | str | `2_1_7` |    
| [cis_ubuntu_2404_services.**7**](vars/main.yml#L427)   | dict | `{}` |    
| [cis_ubuntu_2404_services.7.**name**](vars/main.yml#L427)   | list | `[]` |    
| [cis_ubuntu_2404_services.7.name.**0**](vars/main.yml#L427)   | str | `dovecot.service` |    
| [cis_ubuntu_2404_services.7.name.**1**](vars/main.yml#L427)   | str | `dovecot-socket` |    
| [cis_ubuntu_2404_services.7.**state**](vars/main.yml#L428)   | str | `stopped` |    
| [cis_ubuntu_2404_services.7.**enabled**](vars/main.yml#L429)   | bool | `False` |    
| [cis_ubuntu_2404_services.7.**masked**](vars/main.yml#L430)   | bool | `True` |    
| [cis_ubuntu_2404_services.7.**rule**](vars/main.yml#L431)   | str | `2_1_8` |    
| [cis_ubuntu_2404_services.**8**](vars/main.yml#L432)   | dict | `{}` |    
| [cis_ubuntu_2404_services.8.**name**](vars/main.yml#L432)   | list | `[]` |    
| [cis_ubuntu_2404_services.8.name.**0**](vars/main.yml#L432)   | str | `nfs-kernel-server` |    
| [cis_ubuntu_2404_services.8.**state**](vars/main.yml#L433)   | str | `stopped` |    
| [cis_ubuntu_2404_services.8.**enabled**](vars/main.yml#L434)   | bool | `False` |    
| [cis_ubuntu_2404_services.8.**masked**](vars/main.yml#L435)   | bool | `True` |    
| [cis_ubuntu_2404_services.8.**rule**](vars/main.yml#L436)   | str | `2_1_9` |    
| [cis_ubuntu_2404_services.**9**](vars/main.yml#L437)   | dict | `{}` |    
| [cis_ubuntu_2404_services.9.**name**](vars/main.yml#L437)   | list | `[]` |    
| [cis_ubuntu_2404_services.9.name.**0**](vars/main.yml#L437)   | str | `ypserv` |    
| [cis_ubuntu_2404_services.9.**state**](vars/main.yml#L438)   | str | `stopped` |    
| [cis_ubuntu_2404_services.9.**enabled**](vars/main.yml#L439)   | bool | `False` |    
| [cis_ubuntu_2404_services.9.**masked**](vars/main.yml#L440)   | bool | `True` |    
| [cis_ubuntu_2404_services.9.**rule**](vars/main.yml#L441)   | str | `2_1_10` |    
| [cis_ubuntu_2404_services.**10**](vars/main.yml#L442)   | dict | `{}` |    
| [cis_ubuntu_2404_services.10.**name**](vars/main.yml#L442)   | list | `[]` |    
| [cis_ubuntu_2404_services.10.name.**0**](vars/main.yml#L442)   | str | `cups.service` |    
| [cis_ubuntu_2404_services.10.name.**1**](vars/main.yml#L442)   | str | `cups.socket` |    
| [cis_ubuntu_2404_services.10.**state**](vars/main.yml#L443)   | str | `stopped` |    
| [cis_ubuntu_2404_services.10.**enabled**](vars/main.yml#L444)   | bool | `False` |    
| [cis_ubuntu_2404_services.10.**masked**](vars/main.yml#L445)   | bool | `True` |    
| [cis_ubuntu_2404_services.10.**rule**](vars/main.yml#L446)   | str | `2_1_11` |    
| [cis_ubuntu_2404_services.**11**](vars/main.yml#L447)   | dict | `{}` |    
| [cis_ubuntu_2404_services.11.**name**](vars/main.yml#L447)   | list | `[]` |    
| [cis_ubuntu_2404_services.11.name.**0**](vars/main.yml#L447)   | str | `rpcbind.service` |    
| [cis_ubuntu_2404_services.11.name.**1**](vars/main.yml#L447)   | str | `rpcbind.socket` |    
| [cis_ubuntu_2404_services.11.**state**](vars/main.yml#L448)   | str | `stopped` |    
| [cis_ubuntu_2404_services.11.**enabled**](vars/main.yml#L449)   | bool | `False` |    
| [cis_ubuntu_2404_services.11.**masked**](vars/main.yml#L450)   | bool | `True` |    
| [cis_ubuntu_2404_services.11.**rule**](vars/main.yml#L451)   | str | `2_1_12` |    
| [cis_ubuntu_2404_services.**12**](vars/main.yml#L452)   | dict | `{}` |    
| [cis_ubuntu_2404_services.12.**name**](vars/main.yml#L452)   | list | `[]` |    
| [cis_ubuntu_2404_services.12.name.**0**](vars/main.yml#L452)   | str | `rsync` |    
| [cis_ubuntu_2404_services.12.**state**](vars/main.yml#L453)   | str | `stopped` |    
| [cis_ubuntu_2404_services.12.**enabled**](vars/main.yml#L454)   | bool | `False` |    
| [cis_ubuntu_2404_services.12.**masked**](vars/main.yml#L455)   | bool | `True` |    
| [cis_ubuntu_2404_services.12.**rule**](vars/main.yml#L456)   | str | `2_1_13` |    
| [cis_ubuntu_2404_services.**13**](vars/main.yml#L457)   | dict | `{}` |    
| [cis_ubuntu_2404_services.13.**name**](vars/main.yml#L457)   | list | `[]` |    
| [cis_ubuntu_2404_services.13.name.**0**](vars/main.yml#L457)   | str | `smbd` |    
| [cis_ubuntu_2404_services.13.**state**](vars/main.yml#L458)   | str | `stopped` |    
| [cis_ubuntu_2404_services.13.**enabled**](vars/main.yml#L459)   | bool | `False` |    
| [cis_ubuntu_2404_services.13.**masked**](vars/main.yml#L460)   | bool | `True` |    
| [cis_ubuntu_2404_services.13.**rule**](vars/main.yml#L461)   | str | `2_1_14` |    
| [cis_ubuntu_2404_services.**14**](vars/main.yml#L462)   | dict | `{}` |    
| [cis_ubuntu_2404_services.14.**name**](vars/main.yml#L462)   | list | `[]` |    
| [cis_ubuntu_2404_services.14.name.**0**](vars/main.yml#L462)   | str | `snmpd` |    
| [cis_ubuntu_2404_services.14.**state**](vars/main.yml#L463)   | str | `stopped` |    
| [cis_ubuntu_2404_services.14.**enabled**](vars/main.yml#L464)   | bool | `False` |    
| [cis_ubuntu_2404_services.14.**masked**](vars/main.yml#L465)   | bool | `True` |    
| [cis_ubuntu_2404_services.14.**rule**](vars/main.yml#L466)   | str | `2_1_15` |    
| [cis_ubuntu_2404_services.**15**](vars/main.yml#L467)   | dict | `{}` |    
| [cis_ubuntu_2404_services.15.**name**](vars/main.yml#L467)   | list | `[]` |    
| [cis_ubuntu_2404_services.15.name.**0**](vars/main.yml#L467)   | str | `tftpd-hpa` |    
| [cis_ubuntu_2404_services.15.**state**](vars/main.yml#L468)   | str | `stopped` |    
| [cis_ubuntu_2404_services.15.**enabled**](vars/main.yml#L469)   | bool | `False` |    
| [cis_ubuntu_2404_services.15.**masked**](vars/main.yml#L470)   | bool | `True` |    
| [cis_ubuntu_2404_services.15.**rule**](vars/main.yml#L471)   | str | `2_1_16` |    
| [cis_ubuntu_2404_services.**16**](vars/main.yml#L472)   | dict | `{}` |    
| [cis_ubuntu_2404_services.16.**name**](vars/main.yml#L472)   | list | `[]` |    
| [cis_ubuntu_2404_services.16.name.**0**](vars/main.yml#L472)   | str | `squid` |    
| [cis_ubuntu_2404_services.16.**state**](vars/main.yml#L473)   | str | `stopped` |    
| [cis_ubuntu_2404_services.16.**enabled**](vars/main.yml#L474)   | bool | `False` |    
| [cis_ubuntu_2404_services.16.**masked**](vars/main.yml#L475)   | bool | `True` |    
| [cis_ubuntu_2404_services.16.**rule**](vars/main.yml#L476)   | str | `2_1_17` |    
| [cis_ubuntu_2404_services.**17**](vars/main.yml#L477)   | dict | `{}` |    
| [cis_ubuntu_2404_services.17.**name**](vars/main.yml#L477)   | list | `[]` |    
| [cis_ubuntu_2404_services.17.name.**0**](vars/main.yml#L477)   | str | `apache2.service` |    
| [cis_ubuntu_2404_services.17.name.**1**](vars/main.yml#L477)   | str | `apache2.socket` |    
| [cis_ubuntu_2404_services.17.name.**2**](vars/main.yml#L477)   | str | `nginx` |    
| [cis_ubuntu_2404_services.17.**state**](vars/main.yml#L478)   | str | `stopped` |    
| [cis_ubuntu_2404_services.17.**enabled**](vars/main.yml#L479)   | bool | `False` |    
| [cis_ubuntu_2404_services.17.**masked**](vars/main.yml#L480)   | bool | `True` |    
| [cis_ubuntu_2404_services.17.**rule**](vars/main.yml#L481)   | str | `2_1_18` |    
| [cis_ubuntu_2404_services.**18**](vars/main.yml#L482)   | dict | `{}` |    
| [cis_ubuntu_2404_services.18.**name**](vars/main.yml#L482)   | list | `[]` |    
| [cis_ubuntu_2404_services.18.name.**0**](vars/main.yml#L482)   | str | `xinetd` |    
| [cis_ubuntu_2404_services.18.**state**](vars/main.yml#L483)   | str | `stopped` |    
| [cis_ubuntu_2404_services.18.**enabled**](vars/main.yml#L484)   | bool | `False` |    
| [cis_ubuntu_2404_services.18.**masked**](vars/main.yml#L485)   | bool | `True` |    
| [cis_ubuntu_2404_services.18.**rule**](vars/main.yml#L486)   | str | `2_1_19` |    
| [cis_ubuntu_2404_services.**19**](vars/main.yml#L487)   | dict | `{}` |    
| [cis_ubuntu_2404_services.19.**name**](vars/main.yml#L487)   | list | `[]` |    
| [cis_ubuntu_2404_services.19.name.**0**](vars/main.yml#L487)   | str | `chrony` |    
| [cis_ubuntu_2404_services.19.**state**](vars/main.yml#L488)   | str | `stopped` |    
| [cis_ubuntu_2404_services.19.**enabled**](vars/main.yml#L489)   | bool | `False` |    
| [cis_ubuntu_2404_services.19.**masked**](vars/main.yml#L490)   | bool | `True` |    
| [cis_ubuntu_2404_services.19.**rule**](vars/main.yml#L491)   | str | `2_3_2_2` |    
| [cis_ubuntu_2404_services.**20**](vars/main.yml#L492)   | dict | `{}` |    
| [cis_ubuntu_2404_services.20.**name**](vars/main.yml#L492)   | list | `[]` |    
| [cis_ubuntu_2404_services.20.name.**0**](vars/main.yml#L492)   | str | `systemd-timesyncd` |    
| [cis_ubuntu_2404_services.20.**state**](vars/main.yml#L493)   | str | `started` |    
| [cis_ubuntu_2404_services.20.**enabled**](vars/main.yml#L494)   | bool | `True` |    
| [cis_ubuntu_2404_services.20.**masked**](vars/main.yml#L495)   | bool | `False` |    
| [cis_ubuntu_2404_services.20.**rule**](vars/main.yml#L496)   | str | `2_3_2_2` |    
| [cis_ubuntu_2404_services.**21**](vars/main.yml#L497)   | dict | `{}` |    
| [cis_ubuntu_2404_services.21.**name**](vars/main.yml#L497)   | list | `[]` |    
| [cis_ubuntu_2404_services.21.name.**0**](vars/main.yml#L497)   | str | `chrony` |    
| [cis_ubuntu_2404_services.21.**state**](vars/main.yml#L498)   | str | `started` |    
| [cis_ubuntu_2404_services.21.**enabled**](vars/main.yml#L499)   | bool | `True` |    
| [cis_ubuntu_2404_services.21.**masked**](vars/main.yml#L500)   | bool | `False` |    
| [cis_ubuntu_2404_services.21.**rule**](vars/main.yml#L501)   | str | `2_3_3_3` |    
| [cis_ubuntu_2404_services.**22**](vars/main.yml#L502)   | dict | `{}` |    
| [cis_ubuntu_2404_services.22.**name**](vars/main.yml#L502)   | list | `[]` |    
| [cis_ubuntu_2404_services.22.name.**0**](vars/main.yml#L502)   | str | `systemd-timesyncd` |    
| [cis_ubuntu_2404_services.22.**state**](vars/main.yml#L503)   | str | `stopped` |    
| [cis_ubuntu_2404_services.22.**enabled**](vars/main.yml#L504)   | bool | `False` |    
| [cis_ubuntu_2404_services.22.**masked**](vars/main.yml#L505)   | bool | `True` |    
| [cis_ubuntu_2404_services.22.**rule**](vars/main.yml#L506)   | str | `2_3_3_3` |    


### Tasks


#### File: tasks/01_kernel_modules.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Disable kernel modules | dtvlinux.cis_hardening.disable_modules | True |

#### File: tasks/02_disk_partitions.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Manage dedicated disk partitions block | block | True |
| Resolve dedicated disk devices real name | ansible.builtin.shell | False |
| Set dedicated disk check fact | ansible.builtin.set_fact | False |
| Fail if dedicated disk does not meet requirements | ansible.builtin.fail | True |
| Create dedicated LVM partitions | dtvlinux.cis_hardening.dedicated_disk_partition | True |
| Update /etc/fstab with dedicated disk mount options | ansible.posix.mount | True |
| Manage existing partitions block | block | True |
| Update /etc/fstab and remount for existing partitions | ansible.posix.mount | True |
| Report CIS rule failure when a separate partition is required but does not exist | ansible.builtin.set_fact | True |
| Ensure /dev/shm is a separate tmpfs partition with required mount options (1.1.2.2.[1-4]) | ansible.posix.mount | True |

#### File: tasks/03_prelink.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Ensure prelink is not installed ¦ Restore binaries (1.5.4) | ansible.builtin.command | True |

#### File: tasks/04_package_management.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Update APT cache | ansible.builtin.apt | False |
| Ensure GPG keys are configured ¦ Manual Actions Report (1.2.1.1) | dtvlinux.cis_hardening.check_gpg_keys | True |
| Ensure package manager repositories are configured ¦ Manual Actions Report (1.2.1.2) | dtvlinux.cis_hardening.check_repositories | True |
| Ensure updates, patches, and additional security software are installed ¦ Manual Actions Report (1.2.2.1) | dtvlinux.cis_hardening.check_package_updates | True |
| Manage package state | ansible.builtin.apt | True |
| Divert files to avoid overrides | community.general.dpkg_divert | True |

#### File: tasks/05_apparmor.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Ensure AppArmor is enabled in the bootloader configuration ¦ Audit (1.3.1.2) | ansible.builtin.shell | True |
| Ensure AppArmor is enabled in the bootloader configuration ¦ GRUB update (1.3.1.2) | ansible.builtin.replace | True |
| Ensure all AppArmor Profiles are in enforce or complain mode (1.3.1.3 / 1.3.1.4) | dtvlinux.cis_hardening.apparmor_mode | True |

#### File: tasks/06_bootloader.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Ensure bootloader password is set ¦ Block (1.4.1) | block | True |
| Ensure bootloader password is set ¦ Protect --unrestricted from package override (1.4.1) | ansible.builtin.copy | True |
| Ensure bootloader password is set ¦ Modify 10_linux (1.4.1) | ansible.builtin.replace | True |
| Ensure bootloader password is set ¦ Grub password template (1.4.1) | ansible.builtin.template | True |
| Ensure access to bootloader config is configured (1.4.2) | ansible.builtin.file | True |

#### File: tasks/07_sysctl.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Manage sysctl settings | ansible.posix.sysctl | True |

#### File: tasks/08_core_dumps.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Ensure core dumps are restricted ¦ Limits (1.5.3) | ansible.builtin.copy | True |
| Ensure core dumps are restricted ¦ systemd-coredump (1.5.3) | community.general.ini_file | True |

#### File: tasks/09_banners.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Manage login banner contents | ansible.builtin.template | True |
| Manage login banner access/permissions | ansible.builtin.file | True |

#### File: tasks/10_gnome_display_manager.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Ensure dconf directories exists | ansible.builtin.file | False |
| Create or edit dconf files | ansible.builtin.lineinfile | True |
| Ensure XDMCP is not enabled (1.7.10) | community.general.ini_file | True |

#### File: tasks/11_services.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Manage services | ansible.builtin.systemd_service | True |
| Ensure only approved services are listening on a network interface ¦ Manual Actions Report (2.1.22) | dtvlinux.cis_hardening.check_listening_services | True |

#### File: tasks/12_mta.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Postfix - Ensure mail transfer agent is configured for local-only mode (2.1.21) | community.general.ini_file | True |
| Exim4 - Ensure mail transfer agent is configured for local-only mode (2.1.21) | ansible.builtin.lineinfile | True |

#### File: tasks/13_ntp.yml

| Name | Module | Has Conditions |
| ---- | ------ | -------------- |
| Configure systemd-timesyncd (2.3.2) | block | True |
| Ensure systemd-timesyncd drop-in directory exists | ansible.builtin.file | False |
| Ensure systemd-timesyncd configured with authorized timeserver (2.3.2.1) | community.general.ini_file | False |
| Configure chrony (2.3.3) | block | True |
| Ensure chrony sources.d directory exists (2.3.3.1) | ansible.builtin.file | True |
| Ensure chrony sources.d directory is referenced (2.3.3.1) | ansible.builtin.lineinfile | True |
| Comment out default pool/server lines in chrony.conf (2.3.3.1) | ansible.builtin.replace | True |
| Ensure chrony configured with authorized timeserver (2.3.3.1) | ansible.builtin.template | True |
| Ensure chrony conf.d directory exists | ansible.builtin.file | True |
| Ensure chrony runs as _chrony user (2.3.3.2) | ansible.builtin.copy | True |
| Ensure _chrony group can read chrony.keys file (2.3.3.2) | ansible.builtin.file | True |

#### File: tasks/main.yml

| Name | Module | Has Conditions | Tags |
| ---- | ------ | -------------- | -----|
| Main task block | block | True | c,i,s,_,u,b,u,n,t,u,_,2,4,0,4 |
| Gather package facts | ansible.builtin.package_facts | False |  |
| Gather service facts | ansible.builtin.service_facts | False |  |
| Advise on the determined CIS level and profile | ansible.builtin.debug | False |  |
| Import kernel module tasks | ansible.builtin.import_tasks | False |  |
| Import disk partition tasks | ansible.builtin.import_tasks | False |  |
| Import prelink tasks | ansible.builtin.import_tasks | False |  |
| Import package management tasks | ansible.builtin.import_tasks | False |  |
| Import package management tasks | ansible.builtin.import_tasks | False |  |
| Import package management tasks | ansible.builtin.import_tasks | False |  |
| Import package management tasks | ansible.builtin.import_tasks | False |  |
| Import core dump tasks | ansible.builtin.import_tasks | False |  |
| Import banner tasks | ansible.builtin.import_tasks | False |  |
| Import GNOME display manager tasks | ansible.builtin.import_tasks | True |  |
| Import services tasks | ansible.builtin.import_tasks | False |  |
| Import MTA tasks | ansible.builtin.import_tasks | False |  |
| Import NTP tasks | ansible.builtin.import_tasks | False |  |
| Flush handlers | ansible.builtin.meta | False |  |







## Author Information
dtvlinux

#### License

GNU General Public License v3.0 or later

#### Minimum Ansible Version

2.16.0

#### Platforms

- **Ubuntu**: ['noble']


#### Dependencies

No dependencies specified.
<!-- DOCSIBLE END -->
