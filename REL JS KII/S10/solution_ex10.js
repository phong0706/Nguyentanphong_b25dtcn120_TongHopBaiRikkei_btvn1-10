const calculateTotalPower = (list) => {
  return list
    .filter(device => device.isActive === true)
    .reduce((sum, device) => sum + device.powerWatts, 0);
};

const turnOffAllDevices = (list) => {
  list.forEach(device => {
    device.isActive = false;
  });
};

const getDevicesSummary = (list) => {
  const activeCount = list.filter(device => device.isActive === true).length;
  const totalPower = calculateTotalPower(list);

  return {
    totalDevices: list.length,
    activeDevices: activeCount,
    totalPowerWatts: totalPower
  };
};

const devices = [
  { id: "DEV_001", name: "Điều hòa", room: "Phòng Khách", powerWatts: 1100, isActive: true },
  { id: "DEV_002", name: "Đèn LED", room: "Phòng Ngủ", powerWatts: 40, isActive: true },
  { id: "DEV_003", name: "Quạt máy", room: "Phòng Khách", powerWatts: 60, isActive: false }
];

console.log("Tổng công suất tiêu thụ đang bật:", calculateTotalPower(devices));
console.log("Bản tóm tắt thiết bị:", getDevicesSummary(devices));

turnOffAllDevices(devices);
console.log("Sau khi tắt tất cả thiết bị:", devices);
console.log("Bản tóm tắt sau khi tắt:", getDevicesSummary(devices));