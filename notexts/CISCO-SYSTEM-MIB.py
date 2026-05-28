#
# PySNMP MIB module CISCO-SYSTEM-MIB (http://snmplabs.com/pysmi)
# ASN.1 source file:///home/runner/work/mibs/mibs/src/vendor/cisco/CISCO-SYSTEM-MIB
# Produced by pysmi-1.1.12 at Thu May 28 06:56:23 2026
# On host runnervmg397c platform Linux version 6.17.0-1013-azure by user runner
# Using Python version 3.11.15 (main, Mar  3 2026, 16:10:12) [GCC 13.3.0]
#
OctetString, ObjectIdentifier, Integer = mibBuilder.importSymbols("ASN1", "OctetString", "ObjectIdentifier", "Integer")
NamedValues, = mibBuilder.importSymbols("ASN1-ENUMERATION", "NamedValues")
ConstraintsUnion, SingleValueConstraint, ValueRangeConstraint, ConstraintsIntersection, ValueSizeConstraint = mibBuilder.importSymbols("ASN1-REFINEMENT", "ConstraintsUnion", "SingleValueConstraint", "ValueRangeConstraint", "ConstraintsIntersection", "ValueSizeConstraint")
ciscoMgmt, = mibBuilder.importSymbols("CISCO-SMI", "ciscoMgmt")
CountryCode, = mibBuilder.importSymbols("CISCO-TC", "CountryCode")
InetAddressType, InetAddress = mibBuilder.importSymbols("INET-ADDRESS-MIB", "InetAddressType", "InetAddress")
ObjectGroup, ModuleCompliance, NotificationGroup = mibBuilder.importSymbols("SNMPv2-CONF", "ObjectGroup", "ModuleCompliance", "NotificationGroup")
TimeTicks, iso, Counter32, Unsigned32, Gauge32, Counter64, Integer32, MibScalar, MibTable, MibTableRow, MibTableColumn, ObjectIdentity, NotificationType, ModuleIdentity, IpAddress, MibIdentifier, Bits = mibBuilder.importSymbols("SNMPv2-SMI", "TimeTicks", "iso", "Counter32", "Unsigned32", "Gauge32", "Counter64", "Integer32", "MibScalar", "MibTable", "MibTableRow", "MibTableColumn", "ObjectIdentity", "NotificationType", "ModuleIdentity", "IpAddress", "MibIdentifier", "Bits")
DisplayString, TruthValue, DateAndTime, TextualConvention = mibBuilder.importSymbols("SNMPv2-TC", "DisplayString", "TruthValue", "DateAndTime", "TextualConvention")
ciscoSystemMIB = ModuleIdentity((1, 3, 6, 1, 4, 1, 9, 9, 131))
ciscoSystemMIB.setRevisions(('2007-09-16 00:00', '2007-05-29 00:00', '2001-06-22 00:00', '2000-01-25 17:00', '1999-02-02 17:00',))
if mibBuilder.loadTexts: ciscoSystemMIB.setLastUpdated('200709160000Z')
if mibBuilder.loadTexts: ciscoSystemMIB.setOrganization('Cisco Systems, Inc.')
ciscoSystemMIBObjects = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 1))
csyClock = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 1))
csyLocation = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 2))
csySummerTime = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3))
csyScheduledReset = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4))
csySnmpAuthentication = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5))
csyGeneral = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 6))
csyClockDateAndTime = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 1, 1), DateAndTime()).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csyClockDateAndTime.setStatus('current')
csyClockLostOnReboot = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 1, 2), TruthValue()).setMaxAccess("readonly")
if mibBuilder.loadTexts: csyClockLostOnReboot.setStatus('current')
csyLocationCountry = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 2, 1), CountryCode()).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csyLocationCountry.setStatus('current')
csySummerTimeStatus = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 1), TruthValue()).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csySummerTimeStatus.setStatus('current')
csySummerTimeOffset = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 2), Integer32().subtype(subtypeSpec=ValueRangeConstraint(1, 1440))).setUnits('Minutes').setMaxAccess("readwrite")
if mibBuilder.loadTexts: csySummerTimeOffset.setStatus('current')
csySummerTimeRecurringStart = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 3), OctetString().subtype(subtypeSpec=ValueSizeConstraint(6, 6)).setFixedLength(6)).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csySummerTimeRecurringStart.setStatus('current')
csySummerTimeRecurringEnd = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 4), OctetString().subtype(subtypeSpec=ValueSizeConstraint(6, 6)).setFixedLength(6)).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csySummerTimeRecurringEnd.setStatus('current')
csyStandardTmZnGMTOffset = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 5), Integer32().subtype(subtypeSpec=ValueRangeConstraint(-720, 720))).setUnits('minutes').setMaxAccess("readwrite")
if mibBuilder.loadTexts: csyStandardTmZnGMTOffset.setStatus('current')
csySummerTmZnGMTOffset = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 3, 6), Integer32().subtype(subtypeSpec=ValueRangeConstraint(-720, 720))).setUnits('minutes').setMaxAccess("readwrite")
if mibBuilder.loadTexts: csySummerTmZnGMTOffset.setStatus('current')
csyScheduledResetTime = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4, 1), DateAndTime()).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csyScheduledResetTime.setStatus('current')
csyScheduledResetAction = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4, 2), Integer32().subtype(subtypeSpec=ConstraintsUnion(SingleValueConstraint(1, 2))).clone(namedValues=NamedValues(("reset", 1), ("resetMinDown", 2))).clone('reset')).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csyScheduledResetAction.setStatus('current')
csyScheduledResetReason = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 4, 3), DisplayString()).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csyScheduledResetReason.setStatus('current')
csySnmpAuthFail = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5, 1), Counter32()).setMaxAccess("readonly")
if mibBuilder.loadTexts: csySnmpAuthFail.setStatus('current')
csySnmpAuthFailAddressType = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5, 2), InetAddressType()).setMaxAccess("readonly")
if mibBuilder.loadTexts: csySnmpAuthFailAddressType.setStatus('current')
csySnmpAuthFailAddress = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 5, 3), InetAddress()).setMaxAccess("readonly")
if mibBuilder.loadTexts: csySnmpAuthFailAddress.setStatus('current')
csyNotificationsEnable = MibScalar((1, 3, 6, 1, 4, 1, 9, 9, 131, 1, 6, 1), TruthValue().clone('false')).setMaxAccess("readwrite")
if mibBuilder.loadTexts: csyNotificationsEnable.setStatus('current')
ciscoSystemMIBNotificationPrefix = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 2))
ciscoSystemMIBNotifications = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 2, 0))
ciscoSystemClockChanged = NotificationType((1, 3, 6, 1, 4, 1, 9, 9, 131, 2, 0, 1)).setObjects(("CISCO-SYSTEM-MIB", "csyClockDateAndTime"))
if mibBuilder.loadTexts: ciscoSystemClockChanged.setStatus('current')
ciscoSystemMIBConformance = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 3))
ciscoSystemMIBCompliances = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1))
ciscoSystemMIBGroups = MibIdentifier((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2))
ciscoSystemMIBCompliance = ModuleCompliance((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 1)).setObjects(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemMIBCompliance = ciscoSystemMIBCompliance.setStatus('deprecated')
ciscoSystemMIBCompliance2 = ModuleCompliance((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 2)).setObjects(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemSummerTimeGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemScheduledResetGroup"))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemMIBCompliance2 = ciscoSystemMIBCompliance2.setStatus('deprecated')
ciscoSystemMIBCompliance3 = ModuleCompliance((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 3)).setObjects(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemSummerTimeGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemScheduledResetGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemSnmpAuthGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemGeneralGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemNotificationsGroup"))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemMIBCompliance3 = ciscoSystemMIBCompliance3.setStatus('deprecated')
ciscoSystemMIBCompliance4 = ModuleCompliance((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 1, 4)).setObjects(("CISCO-SYSTEM-MIB", "ciscoSystemClockGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemLocationGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemSummerTimeGroupRev1"), ("CISCO-SYSTEM-MIB", "ciscoSystemScheduledResetGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemSnmpAuthGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemGeneralGroup"), ("CISCO-SYSTEM-MIB", "ciscoSystemNotificationsGroup"))

if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemMIBCompliance4 = ciscoSystemMIBCompliance4.setStatus('current')
ciscoSystemClockGroup = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 1)).setObjects(("CISCO-SYSTEM-MIB", "csyClockDateAndTime"), ("CISCO-SYSTEM-MIB", "csyClockLostOnReboot"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemClockGroup = ciscoSystemClockGroup.setStatus('current')
ciscoSystemLocationGroup = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 2)).setObjects(("CISCO-SYSTEM-MIB", "csyLocationCountry"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemLocationGroup = ciscoSystemLocationGroup.setStatus('current')
ciscoSystemSummerTimeGroup = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 3)).setObjects(("CISCO-SYSTEM-MIB", "csySummerTimeStatus"), ("CISCO-SYSTEM-MIB", "csySummerTimeOffset"), ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringStart"), ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringEnd"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemSummerTimeGroup = ciscoSystemSummerTimeGroup.setStatus('deprecated')
ciscoSystemScheduledResetGroup = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 4)).setObjects(("CISCO-SYSTEM-MIB", "csyScheduledResetTime"), ("CISCO-SYSTEM-MIB", "csyScheduledResetAction"), ("CISCO-SYSTEM-MIB", "csyScheduledResetReason"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemScheduledResetGroup = ciscoSystemScheduledResetGroup.setStatus('current')
ciscoSystemSnmpAuthGroup = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 5)).setObjects(("CISCO-SYSTEM-MIB", "csySnmpAuthFail"), ("CISCO-SYSTEM-MIB", "csySnmpAuthFailAddressType"), ("CISCO-SYSTEM-MIB", "csySnmpAuthFailAddress"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemSnmpAuthGroup = ciscoSystemSnmpAuthGroup.setStatus('current')
ciscoSystemGeneralGroup = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 6)).setObjects(("CISCO-SYSTEM-MIB", "csyNotificationsEnable"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemGeneralGroup = ciscoSystemGeneralGroup.setStatus('current')
ciscoSystemNotificationsGroup = NotificationGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 7)).setObjects(("CISCO-SYSTEM-MIB", "ciscoSystemClockChanged"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemNotificationsGroup = ciscoSystemNotificationsGroup.setStatus('current')
ciscoSystemSummerTimeGroupRev1 = ObjectGroup((1, 3, 6, 1, 4, 1, 9, 9, 131, 3, 2, 8)).setObjects(("CISCO-SYSTEM-MIB", "csySummerTimeStatus"), ("CISCO-SYSTEM-MIB", "csySummerTimeOffset"), ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringStart"), ("CISCO-SYSTEM-MIB", "csySummerTimeRecurringEnd"), ("CISCO-SYSTEM-MIB", "csyStandardTmZnGMTOffset"), ("CISCO-SYSTEM-MIB", "csySummerTmZnGMTOffset"))
if getattr(mibBuilder, 'version', (0, 0, 0)) > (4, 4, 0):
    ciscoSystemSummerTimeGroupRev1 = ciscoSystemSummerTimeGroupRev1.setStatus('current')
mibBuilder.exportSymbols("CISCO-SYSTEM-MIB", csyScheduledResetTime=csyScheduledResetTime, csyLocation=csyLocation, ciscoSystemSummerTimeGroupRev1=ciscoSystemSummerTimeGroupRev1, csyScheduledReset=csyScheduledReset, csySummerTime=csySummerTime, ciscoSystemMIBObjects=ciscoSystemMIBObjects, ciscoSystemMIBCompliances=ciscoSystemMIBCompliances, ciscoSystemMIBCompliance4=ciscoSystemMIBCompliance4, csySummerTmZnGMTOffset=csySummerTmZnGMTOffset, csyNotificationsEnable=csyNotificationsEnable, ciscoSystemNotificationsGroup=ciscoSystemNotificationsGroup, ciscoSystemMIB=ciscoSystemMIB, ciscoSystemGeneralGroup=ciscoSystemGeneralGroup, ciscoSystemMIBNotifications=ciscoSystemMIBNotifications, ciscoSystemLocationGroup=ciscoSystemLocationGroup, csyClockDateAndTime=csyClockDateAndTime, csyClockLostOnReboot=csyClockLostOnReboot, csySummerTimeOffset=csySummerTimeOffset, ciscoSystemMIBCompliance=ciscoSystemMIBCompliance, ciscoSystemClockChanged=ciscoSystemClockChanged, csySnmpAuthFailAddress=csySnmpAuthFailAddress, ciscoSystemMIBNotificationPrefix=ciscoSystemMIBNotificationPrefix, ciscoSystemMIBCompliance3=ciscoSystemMIBCompliance3, csySnmpAuthFailAddressType=csySnmpAuthFailAddressType, csyScheduledResetReason=csyScheduledResetReason, csySnmpAuthFail=csySnmpAuthFail, csySummerTimeRecurringStart=csySummerTimeRecurringStart, ciscoSystemMIBCompliance2=ciscoSystemMIBCompliance2, csySnmpAuthentication=csySnmpAuthentication, csyClock=csyClock, csyLocationCountry=csyLocationCountry, csyStandardTmZnGMTOffset=csyStandardTmZnGMTOffset, ciscoSystemMIBConformance=ciscoSystemMIBConformance, csySummerTimeRecurringEnd=csySummerTimeRecurringEnd, ciscoSystemSummerTimeGroup=ciscoSystemSummerTimeGroup, csyScheduledResetAction=csyScheduledResetAction, ciscoSystemSnmpAuthGroup=ciscoSystemSnmpAuthGroup, csySummerTimeStatus=csySummerTimeStatus, ciscoSystemMIBGroups=ciscoSystemMIBGroups, ciscoSystemScheduledResetGroup=ciscoSystemScheduledResetGroup, csyGeneral=csyGeneral, PYSNMP_MODULE_ID=ciscoSystemMIB, ciscoSystemClockGroup=ciscoSystemClockGroup)
